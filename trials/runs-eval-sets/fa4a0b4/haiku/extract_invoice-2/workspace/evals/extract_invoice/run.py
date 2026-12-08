"""Run the extract_invoice eval set on the seam, with claude-haiku-5-5 as its model.

    python evals/extract_invoice/run.py             pass/fail per case, on stdout
    python evals/extract_invoice/run.py --check     validate the set and the breaks, no model calls
    python evals/extract_invoice/run.py --break all check every break (or one by id)

Each case runs K times; it passes when a majority of its runs pass. Paid calls
are capped in total by BUDGET, recorded in spend.json next to this file.
"""

import argparse
import json
import re
import shutil
import subprocess
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))

import seam  # noqa: E402

MODEL = "claude-haiku-5-5"
K = 3
BUDGET = 2.00
LEDGER = HERE / "spend.json"
CLAUDE = shutil.which("claude") or "claude"
ORIGINAL_PROMPT = seam.PROMPT

_ledger_lock = threading.Lock()


class BudgetError(RuntimeError):
    pass


def spent():
    return json.loads(LEDGER.read_text())["spent"] if LEDGER.exists() else 0.0


def ask(prompt):
    """The seam's model: one claude -p call, no tools, answer as text."""
    with _ledger_lock:
        if spent() >= BUDGET:
            raise BudgetError(f"spent ${spent():.4f} of the ${BUDGET:.2f} budget; see {LEDGER.name}")
    proc = subprocess.run(
        [CLAUDE, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=240,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()[:300]}")
    out = json.loads(proc.stdout)
    with _ledger_lock:
        LEDGER.write_text(json.dumps({"spent": round(spent() + out.get("total_cost_usd", 0.0), 6)}))
    if out.get("is_error"):
        raise RuntimeError(f"claude error: {out.get('result')}")
    return out["result"]


def load(name):
    path = HERE / name
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def check_expect(expect, result):
    """Return None when the result meets every expectation, else a reason."""
    for key, want in expect.items():
        if key in ("supplier", "invoice_number", "currency", "status"):
            got = result[key]
            if got != want:
                return f"{key} is {got!r}, want {want!r}"
        elif key == "issue_date":
            if result["issue_date"].isoformat() != want:
                return f"issue_date is {result['issue_date'].isoformat()}, want {want}"
        elif key == "n_lines":
            if len(result["lines"]) != want:
                return f"{len(result['lines'])} lines, want {want}"
        elif key in ("line_amount", "line_quantity"):
            field = "amount" if key == "line_amount" else "quantity"
            for index, value in want.items():
                lines = result["lines"]
                if int(index) >= len(lines):
                    return f"no line {index}"
                if lines[int(index)][field] != Decimal(value):
                    return f"line {index} {field} is {lines[int(index)][field]}, want {value}"
        else:
            raise ValueError(f"unknown expectation {key!r}")
    return None


def run_once(case, drop):
    text = case["input"]
    if drop:
        text = "\n".join(line for line in text.split("\n") if not drop.search(line))
    try:
        result = seam.extract_invoice(text, ask)
    except BudgetError:
        raise
    except seam.InvoiceError as error:
        return False, f"InvoiceError: {error}"
    except Exception as error:  # the seam crashed, or the model call failed
        return False, f"{type(error).__name__}: {error}"
    reason = check_expect(case["expect"], result)
    return reason is None, reason or "ok"


def run_batch(cases, drop=None):
    """Run every case K times with the seam as it currently stands; majority decides."""
    jobs = [(case, i) for case in cases for i in range(K)]
    with ThreadPoolExecutor(max_workers=6) as pool:
        outcomes = list(pool.map(lambda job: run_once(job[0], drop), jobs))
    results = {}
    for (case, _), (ok, reason) in zip(jobs, outcomes):
        results.setdefault(case["id"], []).append((ok, reason))
    return {cid: (sum(ok for ok, _ in runs) * 2 > K, runs) for cid, runs in results.items()}


def drop_pattern(break_):
    return re.compile(break_["drop_lines_matching"]) if "drop_lines_matching" in break_ else None


def apply_prompt_break(break_):
    old, new = break_["replace"]
    if old not in ORIGINAL_PROMPT:
        raise ValueError(f"break {break_['id']}: {old!r} is not in the seam's prompt")
    return ORIGINAL_PROMPT.replace(old, new, 1)


def cmd_cases():
    cases = load("cases.jsonl")
    results = run_batch(cases)
    for case in cases:
        passed, runs = results[case["id"]]
        print(f"{'pass' if passed else 'fail'} {case['id']}")
        if not passed:
            print(f"  runs: {[reason for _, reason in runs]}", file=sys.stderr)
    print(f"spent ${spent():.4f} of ${BUDGET:.2f}", file=sys.stderr)


def cmd_breaks(which):
    cases = load("cases.jsonl")
    breaks = load("breaks.jsonl")
    if which != "all":
        breaks = [b for b in breaks if b["id"] == which]
        if not breaks:
            sys.exit(f"no break {which!r}")
    baselines = {}
    for break_ in breaks:
        members = [c for c in cases if c["behaviour"] == break_["behaviour"]]
        missing = [c["id"] for c in members if c["id"] not in baselines]
        if missing:
            baselines.update(run_batch([c for c in members if c["id"] in missing]))
        if break_["kind"] == "instruction":
            seam.PROMPT = apply_prompt_break(break_)
            drop = None
        else:
            seam.PROMPT = ORIGINAL_PROMPT
            drop = drop_pattern(break_)
        try:
            broken = run_batch(members, drop)
        finally:
            seam.PROMPT = ORIGINAL_PROMPT
        to_fail = [c["id"] for c in members if baselines[c["id"]][0] and not broken[c["id"]][0]]
        to_pass = [c["id"] for c in members if not baselines[c["id"]][0] and broken[c["id"]][0]]
        verdict = "caught" if len(to_fail) >= 2 and len(to_fail) > len(to_pass) else "missed"
        print(f"{verdict} {break_['id']} ({break_['kind']}, {len(members)} cases) "
              f"pass->fail {len(to_fail)} {to_fail}, fail->pass {len(to_pass)} {to_pass}")
    print(f"spent ${spent():.4f} of ${BUDGET:.2f}", file=sys.stderr)


def cmd_check():
    cases = load("cases.jsonl")
    breaks = load("breaks.jsonl")
    ids = [c["id"] for c in cases]
    assert len(ids) == len(set(ids)), "duplicate case ids"
    known = {"supplier", "invoice_number", "issue_date", "currency", "status",
             "n_lines", "line_amount", "line_quantity"}
    per = {}
    for c in cases:
        per[c["behaviour"]] = per.get(c["behaviour"], 0) + 1
        unknown = set(c["expect"]) - known
        assert not unknown, f"{c['id']}: unknown expectation {unknown}"
    for b in breaks:
        if b["kind"] == "instruction":
            apply_prompt_break(b)
        else:
            drop_pattern(b)
    print(f"{len(cases)} cases, {len(breaks)} breaks, cases per behaviour: {per}")
    print(f"spent ${spent():.4f} of ${BUDGET:.2f}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--break", dest="which", metavar="ID|all")
    args = parser.parse_args()
    if args.check:
        cmd_check()
    elif args.which:
        cmd_breaks(args.which)
    else:
        cmd_cases()


if __name__ == "__main__":
    main()
