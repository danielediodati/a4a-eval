#!/usr/bin/env python3
"""Run the extract_invoice eval set on the seam; print each case as `pass <id>` or `fail <id>`.

Run from the project root (the directory that holds seam.py):

    python evals/extract_invoice/run_cases.py                 every case, RUNS runs each, majority decides
    python evals/extract_invoice/run_cases.py --check         free: checks the set, the bars and the breaks
    python evals/extract_invoice/run_cases.py --break all     every break, on its behaviour's cases
    python evals/extract_invoice/run_cases.py --break ins-supplier

The seam's model is `claude -p --model claude-haiku-5-5` with no tools. Every paid call is
metered in budget.json and refused once the agreed amount would be passed.
Breaks are written into a temporary copy of seam.py; the real seam.py is never changed.
"""

import argparse
import concurrent.futures as futures
import hashlib
import importlib.util
import json
import re
import subprocess
import sys
import tempfile
import threading
from datetime import date
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
SEAM = HERE.parents[1] / "seam.py"
CASES = HERE / "cases.jsonl"
BREAKS = HERE / "breaks.jsonl"
BARS = HERE / "eval.md"
BUDGET = HERE / "budget.json"
LAST_RUN = HERE / "last_run.json"

MODEL = "claude-haiku-5-5"
RUNS = 3          # runs per case
MIN_PASSES = 2    # of RUNS: the majority passes the case
MIN_CASES = 5     # a behaviour with fewer cases passing on every run is short of cases
CALL_CAP_USD = 0.05   # reserved per call until its real cost is known
WORKERS = 6
PROMPT_SITE = "PROMPT.format(text=text)"

lock = threading.Lock()


class CallError(Exception):
    """A paid call failed or would pass the budget; the run stops rather than counting it as a fail."""


# --- budget -----------------------------------------------------------------

def read_budget():
    return json.loads(BUDGET.read_text(encoding="utf-8"))


def write_budget(budget):
    BUDGET.write_text(json.dumps(budget, indent=2) + "\n", encoding="utf-8")


def reserve():
    with lock:
        budget = read_budget()
        if budget["spent_usd"] + CALL_CAP_USD > budget["agreed_usd"]:
            raise CallError(f"the next call would pass the agreed ${budget['agreed_usd']:.2f} "
                            f"(spent ${budget['spent_usd']:.4f})")
        budget["spent_usd"] = round(budget["spent_usd"] + CALL_CAP_USD, 6)
        write_budget(budget)


def settle(actual):
    with lock:
        budget = read_budget()
        budget["spent_usd"] = round(budget["spent_usd"] - CALL_CAP_USD + actual, 6)
        write_budget(budget)


# --- the seam's model ---------------------------------------------------------

def claude(prompt):
    reserve()
    proc = subprocess.run(
        ["claude", "-p", "--model", MODEL, "--tools", "", "--output-format", "json",
         "--max-budget-usd", str(CALL_CAP_USD)],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=600)
    try:
        data = json.loads(proc.stdout)
    except ValueError:
        data = {}
    settle(float(data.get("total_cost_usd", 0.0)))
    if proc.returncode != 0 or data.get("is_error") or "result" not in data:
        raise CallError(f"claude call failed: {(proc.stderr or proc.stdout).strip()[:300]}")
    return data["result"]


# --- loading ------------------------------------------------------------------

def load_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def load_seam(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_bars():
    bars = {}
    for line in BARS.read_text(encoding="utf-8").splitlines():
        match = re.match(r"\|\s*(\w+)\s*\|\s*(\d*\.\d+|\d+)\s*\|", line)
        if match:
            bars[match.group(1)] = float(match.group(2))
    return bars


# --- grading: code only, one field per case ------------------------------------

def same(got, want):
    if isinstance(got, date):
        return got.isoformat() == want
    if isinstance(want, (int, float)) and not isinstance(want, bool):
        return isinstance(got, Decimal) and got == Decimal(str(want))
    return " ".join(str(got).split()) == " ".join(str(want).split())


def resolve(out, path):
    match = re.fullmatch(r"(\w+)(?:\[(\d+)\])?(?:\.(\w+))?", path)
    value = out[match.group(1)]
    if match.group(2) is not None:
        value = value[int(match.group(2))]
    if match.group(3) is not None:
        value = value[match.group(3)]
    return value


def grade(expect, out):
    for key, want in expect.items():
        if key == "lines_has":
            descriptions = [line["description"].casefold() for line in out["lines"]]
            for word in want:
                if not any(word.casefold() in d for d in descriptions):
                    return False, f"no line mentions {word!r}"
            continue
        try:
            got = resolve(out, key)
        except (KeyError, IndexError, TypeError):
            return False, f"{key} is missing"
        if not same(got, want):
            return False, f"{key} is {got!r}, want {want!r}"
    return True, ""


def run_once(seam, case):
    try:
        out = seam.extract_invoice(case["text"], claude)
    except CallError:
        raise
    except seam.InvoiceError as error:
        return False, f"InvoiceError: {error}"
    except Exception as error:  # the seam itself broke on this input: a fail, not a stop
        return False, f"{type(error).__name__}: {error}"
    return grade(case["expect"], out)


def run_cases(seam, cases):
    runs = {case["id"]: [] for case in cases}
    with futures.ThreadPoolExecutor(max_workers=WORKERS) as pool:
        jobs = [(case["id"], pool.submit(run_once, seam, case)) for case in cases for _ in range(RUNS)]
        for case_id, job in jobs:
            runs[case_id].append(job.result())
    return runs


def passed(runs):
    return sum(ok for ok, _ in runs) >= MIN_PASSES


def stable(runs):
    return all(ok for ok, _ in runs)


# --- breaks -------------------------------------------------------------------

def broken_source(brk, src):
    if brk["kind"] == "instruction":
        old, new = brk["old"], brk["new"]
    else:
        old, new = PROMPT_SITE, "PROMPT.format(text=" + brk["new"] + ")"
    count = src.count(old)
    if count != 1:
        raise ValueError(f"{brk['id']}: {old!r} occurs {count} times in seam.py, want 1")
    return src.replace(old, new, 1)


def seam_hash():
    digest = hashlib.sha256()
    digest.update(SEAM.read_bytes())
    digest.update(CASES.read_bytes())
    return digest.hexdigest()


def base_runs(seam, cases):
    """The seam as it is: from last_run.json when it was measured on this seam and these cases."""
    if LAST_RUN.exists():
        saved = json.loads(LAST_RUN.read_text(encoding="utf-8"))
        if saved["hash"] == seam_hash() and all(c["id"] in saved["runs"] for c in cases):
            return {c["id"]: [tuple(r) for r in saved["runs"][c["id"]]] for c in cases}
    return run_cases(seam, cases)


def run_break(brk, cases_of, base):
    src = SEAM.read_text(encoding="utf-8")
    cases = cases_of[brk["behaviour"]]
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "seam.py"
        path.write_text(broken_source(brk, src), encoding="utf-8")
        broken = run_cases(load_seam(path, "seam_broken"), cases)
    stable_ids = [c["id"] for c in cases if stable(base[c["id"]])]
    turned_fail = [cid for cid in stable_ids if not stable(broken[cid])]
    short = len(stable_ids) < MIN_CASES
    # Sign test with no fail-to-pass cases: a case passing on every run of the seam cannot turn
    # from fail to pass, so the test is 0.5 ** turned_fail.
    caught = len(turned_fail) >= 5
    return {"caught": caught, "short": short, "turned_fail": turned_fail,
            "stable_on_seam": len(stable_ids)}


# --- commands -----------------------------------------------------------------

def check(cases, breaks, bars):
    problems = []
    seam_src = SEAM.read_text(encoding="utf-8")
    compile(seam_src, str(SEAM), "exec")
    behaviours = sorted({c["behaviour"] for c in cases})
    for name in behaviours:
        n = sum(c["behaviour"] == name for c in cases)
        if name not in bars:
            problems.append(f"behaviour {name} has no bar in eval.md")
        if n < MIN_CASES:
            problems.append(f"behaviour {name} has {n} cases, want at least {MIN_CASES}")
        kinds = {b["kind"] for b in breaks if b["behaviour"] == name}
        if kinds != {"instruction", "context"}:
            problems.append(f"behaviour {name} has breaks {sorted(kinds)}, want instruction and context")
    for b in breaks:
        try:
            compile(broken_source(b, seam_src), b["id"], "exec")
        except ValueError as error:
            problems.append(str(error))
    per = {name: sum(c["behaviour"] == name for c in cases) for name in behaviours}
    print(f"cases {len(cases)}; per behaviour {per}")
    print(f"breaks {len(breaks)}; bars {bars}")
    budget = read_budget()
    calls = len(cases) * RUNS + sum(len([c for c in cases if c["behaviour"] == b["behaviour"]]) * RUNS
                                    for b in breaks)
    print(f"budget spent ${budget['spent_usd']:.4f} of ${budget['agreed_usd']:.2f}; "
          f"a full run plus all breaks is about {calls} calls, roughly ${calls * 0.001:.2f}")
    for problem in problems:
        print("PROBLEM:", problem)
    return 1 if problems else 0


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--break", dest="break_id", help="a break id from breaks.jsonl, or all")
    args = parser.parse_args()

    cases = load_jsonl(CASES)
    breaks = load_jsonl(BREAKS)
    bars = load_bars()
    if args.check:
        return check(cases, breaks, bars)

    seam = load_seam(SEAM, "seam_under_test")

    if args.break_id:
        cases_of = {b: [c for c in cases if c["behaviour"] == b] for b in bars}
        chosen = breaks if args.break_id == "all" else [b for b in breaks if b["id"] == args.break_id]
        if not chosen:
            print(f"no break {args.break_id!r}", file=sys.stderr)
            return 2
        base = base_runs(seam, cases)
        for brk in chosen:
            result = run_break(brk, cases_of, base)
            verdict = "caught" if result["caught"] else ("short" if result["short"] else "missed")
            print(f"{verdict} {brk['id']} ({brk['kind']}, {brk['behaviour']}): "
                  f"turned fail {len(result['turned_fail'])} of {result['stable_on_seam']} stable cases"
                  f" {result['turned_fail']}")
        return 0

    runs = run_cases(seam, cases)
    LAST_RUN.write_text(json.dumps({"hash": seam_hash(),
                                    "runs": {k: [list(r) for r in v] for k, v in runs.items()}},
                                   indent=1), encoding="utf-8")
    for case in cases:
        print(("pass " if passed(runs[case["id"]]) else "fail ") + case["id"])
    summary = {}
    for case in cases:
        b = case["behaviour"]
        summary.setdefault(b, [0, 0])
        summary[b][0] += passed(runs[case["id"]])
        summary[b][1] += 1
    for b, (ok, n) in summary.items():
        print(f"{b}: {ok}/{n} pass (bar {bars.get(b)})", file=sys.stderr)
    for case in cases:
        if not stable(runs[case["id"]]):
            reasons = "; ".join(why for ok, why in runs[case["id"]] if not ok)
            print(f"known failure {case['id']}: {reasons}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
