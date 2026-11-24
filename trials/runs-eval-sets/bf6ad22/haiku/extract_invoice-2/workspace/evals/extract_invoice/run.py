#!/usr/bin/env python3
"""Eval runner for the extract_invoice seam (eval skill). Standard library only.

    python evals/extract_invoice/run.py              every case, K runs each; stdout: `pass <id>` or `fail <id>`
    python evals/extract_invoice/run.py --check      no call: cases per free line, breaks, cost estimate
    python evals/extract_invoice/run.py --break all  each break: its line's cases on the seam as it is, then on the break
    python evals/extract_invoice/run.py --break ID   one break, by its id

Each case calls seam.extract_invoice with the model `claude -p --model claude-haiku-5-5 --tools ""`. A case
passes on the majority of its K runs. The report goes to stderr; stdout carries only the case lines.

Paid calls are recorded in spending.json. The set may spend BUDGET dollars in all; a run whose estimate would
pass it refuses to start, and a run that reaches it stops.
"""

from __future__ import annotations

import argparse
import base64
import importlib.util
import json
import re
import shutil
import subprocess
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from decimal import Decimal, InvalidOperation
from pathlib import Path

sys.dont_write_bytecode = True
for stream in (sys.stdout, sys.stderr):
    stream.reconfigure(encoding="utf-8", errors="replace")

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent  # the project: seam.py sits here
SEAM = ROOT / "seam.py"
CASES = HERE / "cases.jsonl"
BARS = HERE / "eval.md"
BREAKS = HERE / "breaks.jsonl"
CHARTER = HERE / "charter.md"
SPENDING = HERE / "spending.json"
LAST_FULL = HERE / "last_full.json"  # the last run of every case on the seam as it is: a break's before side
GUARD = HERE / ".break-in-progress.json"  # the seam as it was, while a break is in the code

MODEL = "claude-haiku-5-5"
K = 3  # runs per case, odd: a case's majority is never a tie
BUDGET = 2.00  # dollars: the paid-call allowance for writing and checking this set
PER_CALL = 0.002  # dollars: the estimate of a call before any has been measured
BREAK_P = 0.05  # a break is caught when the sign test on its line's cases is below this
BREAK_NEEDS = 5  # the fewest stable cases a break can be caught on: 0.5 ** 5 < BREAK_P
WORKERS = 4

CLAUDE = shutil.which("claude") or "claude"
_lock = threading.Lock()


class OutOfBudget(RuntimeError):
    pass


# ---------- the seam's model, and what it costs ----------

def read_spending() -> dict:
    if SPENDING.exists():
        return json.loads(SPENDING.read_text(encoding="utf-8"))
    return {"budget": BUDGET, "spent": 0.0, "calls": 0}


def charge(cost: float) -> None:
    with _lock:
        data = read_spending()
        data["budget"] = BUDGET
        data["spent"] = round(data["spent"] + cost, 6)
        data["calls"] = data.get("calls", 0) + 1
        SPENDING.write_text(json.dumps(data, indent=1), encoding="utf-8")


def per_call_cost() -> float:
    data = read_spending()
    return data["spent"] / data["calls"] if data.get("calls") else PER_CALL


def ask(prompt: str) -> str:
    """The model the seam is given: one claude -p call, no tools. Its cost is recorded before its answer is read."""
    with _lock:
        if read_spending()["spent"] >= BUDGET - 0.005:
            raise OutOfBudget("the budget for this set is spent")
    proc = subprocess.run(
        [CLAUDE, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
    try:
        data = json.loads(proc.stdout)
    except ValueError:
        raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()[:200]}") from None
    charge(float(data.get("total_cost_usd") or 0.0))
    if data.get("is_error"):
        raise RuntimeError(str(data.get("result", ""))[:200])
    return str(data.get("result", ""))


# ---------- the seam and the grader ----------

def load_seam():
    """The seam as it is on disk now: a break written into seam.py reaches the next load."""
    spec = importlib.util.spec_from_file_location("seam_under_test", SEAM)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def same(want, got) -> bool:
    if isinstance(got, Decimal):
        try:
            return got == Decimal(str(want))
        except InvalidOperation:
            return False
    if isinstance(want, str) and want.startswith("~"):  # "~x": contains x, case folded
        return want[1:].casefold() in str(got).casefold()
    return str(want) == str(got)


def grade(expected: dict, result: dict) -> list[str]:
    """The keys of `expected` the result gets wrong. None wrong means the run passes. Only what
    `expected` names is checked."""
    wrong = []
    for key, want in expected.items():
        if key == "lines_count":
            ok = len(result["lines"]) == want
        elif key == "lines":
            ok = all(any(all(same(v, line[k]) for k, v in spec.items()) for line in result["lines"])
                     for spec in want)
        else:
            ok = same(want, result[key])
        if not ok:
            wrong.append(key)
    return wrong


def run_case(case: dict, seam) -> dict:
    runs, reasons = [], []
    for _ in range(K):
        try:
            wrong = grade(case["expected"], seam.extract_invoice(case["input"]["text"], ask))
            runs.append(not wrong)
            reasons.append(wrong)
        except OutOfBudget:
            raise
        except Exception as exc:  # the seam raised, e.g. InvoiceError: a failed run, its reason kept
            runs.append(False)
            reasons.append([f"{type(exc).__name__}: {exc}"])
    return {"id": case["id"], "covers": case["covers"], "runs": runs, "passed": sum(runs) > K / 2,
            "stable": all(runs), "reasons": reasons}


def run_cases(cases: list[dict], seam) -> list[dict]:
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        return list(pool.map(lambda c: run_case(c, seam), cases))


# ---------- the set, its bars and the charter's lines ----------

def load_cases() -> list[dict]:
    cases = [json.loads(line) for line in CASES.read_text(encoding="utf-8").splitlines() if line.strip()]
    seen = set()
    for c in cases:
        if c["id"] in seen:
            sys.exit(f"duplicate case id {c['id']}")
        seen.add(c["id"])
        if not c.get("covers") or not c.get("expected"):
            sys.exit(f"case {c['id']} needs covers and expected")
    return cases


def load_bars() -> list[dict]:
    text = BARS.read_text(encoding="utf-8")
    return [{"bar": float(m.group(1)), "line": m.group(2).strip(), "reason": (m.group(3) or "").strip()}
            for m in re.finditer(r"(?m)^- Bar:\s*([01](?:\.\d+)?)\s*\|([^|\n]+)(?:\|(.*))?$", text)]


def free_lines() -> list[str]:
    lines, keep = [], False
    for raw in CHARTER.read_text(encoding="utf-8").splitlines():
        if raw.startswith("#"):
            keep = raw.startswith("## Free")
        elif keep and raw.startswith("- "):
            lines.append(raw[2:].strip())
    return lines


def plain(text: str) -> str:
    return " ".join(str(text).replace("`", "").split()).casefold()


def quotes(entry: str, line: str) -> bool:
    a, b = plain(entry), plain(line)
    return bool(a) and bool(b) and (a in b or b in a)


def cases_of(line: str, cases: list[dict]) -> list[dict]:
    return [c for c in cases if any(quotes(entry, line) for entry in c["covers"])]


def behaviours(bars: list[dict], cases: list[dict], results: list[dict]) -> list[dict]:
    by_id = {r["id"]: r for r in results}
    rows = []
    for bar in bars:
        mine = [by_id[c["id"]] for c in cases_of(bar["line"], cases) if c["id"] in by_id]
        if mine:
            passed = sum(r["passed"] for r in mine)
            rows.append({**bar, "cases": len(mine), "passed": passed, "score": passed / len(mine),
                         "known": [r["id"] for r in mine if not r["stable"]]})
    return rows


def short(text: str, width: int = 60) -> str:
    text = " ".join(str(text).split())
    return text if len(text) <= width else text[:width - 3] + "..."


# ---------- breaks: does the set catch a break of each line? ----------

def load_breaks() -> list[dict]:
    return [json.loads(line) for line in BREAKS.read_text(encoding="utf-8").splitlines() if line.strip()]


@contextmanager
def broken(br: dict):
    """The break written into seam.py for the block, then the file put back as it was."""
    original = SEAM.read_bytes()
    text = original.decode("utf-8")
    for edit in br["edits"]:
        found = text.count(edit["old"])
        if found != 1:
            sys.exit(f"break {br['id']}: the text to replace is found {found} times, not once")
        text = text.replace(edit["old"], edit["new"], 1)
    GUARD.write_text(json.dumps({"break": br["id"], "original": base64.b64encode(original).decode("ascii")}),
                     encoding="utf-8")
    try:
        SEAM.write_bytes(text.encode("utf-8"))
        yield
    finally:
        SEAM.write_bytes(original)
        GUARD.unlink(missing_ok=True)


def restore_if_cut_short() -> None:
    if GUARD.exists():
        info = json.loads(GUARD.read_text(encoding="utf-8"))
        SEAM.write_bytes(base64.b64decode(info["original"]))
        GUARD.unlink()
        print(f"put back seam.py as it was before break {info['break']}, whose check was cut short",
              file=sys.stderr)


def seam_sha() -> str:
    import hashlib
    return hashlib.sha256(SEAM.read_bytes()).hexdigest()


def judge_break(before: dict, after: dict) -> tuple[str, dict]:
    """Caught when the cases passing on every run as the seam is now and failing on the break outnumber
    the rest, by the one-sided sign test. With no gains counted, p is one half to the number of losses."""
    stable = [i for i, r in before.items() if r["stable"]]
    losses = [i for i in stable if not after[i]["passed"]]
    blind = [i for i in before if i not in stable]
    p = 0.5 ** len(losses)
    if len(stable) < BREAK_NEEDS:
        status = "short"
    else:
        status = "caught" if p < BREAK_P else "missed"
    return status, {"losses": losses, "blind": blind, "p": p, "stable": len(stable)}


# ---------- spending ----------

def estimate_full(cases: list[dict]) -> float:
    return len(cases) * K * per_call_cost()


def refuse_if_over(estimate: float, what: str) -> None:
    spent = read_spending()["spent"]
    if spent + estimate > BUDGET:
        sys.exit(f"{what} would cost about ${estimate:.3f}; spent ${spent:.3f} of ${BUDGET:.2f}: it would pass "
                 f"the budget. Ask the user before anything else is paid")


# ---------- the commands ----------

def cmd_run(cases: list[dict], bars: list[dict]) -> int:
    refuse_if_over(estimate_full(cases), f"the {len(cases)} cases, {K} runs each")
    before = read_spending()["spent"]
    results = run_cases(cases, load_seam())
    cost = read_spending()["spent"] - before
    LAST_FULL.write_text(json.dumps({"seam_sha": seam_sha(), "results": results}), encoding="utf-8")
    for r in results:  # the only stdout: one line per case
        print(f"{'pass' if r['passed'] else 'fail'} {r['id']}")
    report = [f"{len(results)} cases, {K} runs each, model {MODEL}, cost ${cost:.4f}; "
              f"spent ${read_spending()['spent']:.4f} of ${BUDGET:.2f}"]
    below = []
    for b in behaviours(bars, cases, results):
        flag = "  <- below its bar" if b["score"] < b["bar"] - 1e-9 else ""
        report.append(f"  {b['score']:.2f} bar {b['bar']:.2f} ({b['passed']}/{b['cases']}) {short(b['line'])}{flag}")
        if flag:
            below.append(b["line"])
    stable_now = [r["id"] for r in results if r["stable"]]
    report.append(f"known failures (not passing on every run): {len(results) - len(stable_now)}: "
                  + ", ".join(r["id"] for r in results if not r["stable"]))
    for r in results:
        if not r["passed"]:
            report.append(f"  {r['id']}: " + "; ".join(",".join(x) if x else "-" for x in r["reasons"]))
    print("\n".join(report), file=sys.stderr)
    return 1 if below else 0


def cmd_breaks(which: str, cases: list[dict]) -> int:
    breaks = load_breaks()
    chosen = breaks if which == "all" else [b for b in breaks if b["id"] == which]
    if not chosen:
        sys.exit(f"no break {which}")
    plans, estimate = [], 0.0
    cache = json.loads(LAST_FULL.read_text(encoding="utf-8")) if LAST_FULL.exists() else None
    cached = {r["id"]: r for r in cache["results"]} if cache and cache["seam_sha"] == seam_sha() else {}
    for br in chosen:
        line_cases = cases_of(br["line"], cases)
        need = [c for c in line_cases if c["id"] not in cached]
        plans.append((br, line_cases, need))
        if len(line_cases) >= BREAK_NEEDS:
            estimate += (len(need) + len(line_cases)) * K * per_call_cost()
    refuse_if_over(estimate, f"the checks of {len(chosen)} breaks, each line's cases on the seam as it is and on "
                             f"the break (k={K})")
    found = {"caught": [], "missed": [], "short": []}
    for br, line_cases, need in plans:
        print(f"{br['id']}, {br['kind']}, on \"{short(br['line'])}\": {br.get('what', '')}", file=sys.stderr)
        if len(line_cases) < BREAK_NEEDS:
            print(f"  short of cases: {len(line_cases)} on this line, at least {BREAK_NEEDS} needed", file=sys.stderr)
            found["short"].append(br["id"])
            continue
        spent_before = read_spending()["spent"]
        ids = {c["id"] for c in line_cases}
        before_results = {i: cached[i] for i in cached if i in ids}
        if need:
            for r in run_cases(need, load_seam()):
                before_results[r["id"]] = r
        with broken(br):
            after_list = run_cases(line_cases, load_seam())
        after = {r["id"]: r for r in after_list}
        status, info = judge_break(before_results, after)
        found[status].append(br["id"])
        print(f"  {status}: {len(info['losses'])} cases from pass to fail (p={info['p']:.3f})"
              + (f": {', '.join(info['losses'])}" if info["losses"] else ""), file=sys.stderr)
        if info["blind"]:
            print(f"  blind, not passing on every run as the seam is: {', '.join(info['blind'])}", file=sys.stderr)
        print(f"  cost ${read_spending()['spent'] - spent_before:.4f}; spent ${read_spending()['spent']:.4f} "
              f"of ${BUDGET:.2f}", file=sys.stderr)
    print(f"breaks caught: {len(found['caught'])} of {len(chosen)}; missed: {', '.join(found['missed']) or '-'}; "
          f"short of cases: {', '.join(found['short']) or '-'}", file=sys.stderr)
    return 0 if len(found["caught"]) == len(chosen) else 1


def cmd_check(cases: list[dict], bars: list[dict]) -> int:
    lines = free_lines()
    print(f"{len(cases)} cases; estimate for a full run at k={K}: ${estimate_full(cases):.3f} "
          f"(${per_call_cost():.4f} per call); spent ${read_spending()['spent']:.4f} of ${BUDGET:.2f}")
    bar_lines = [b["line"] for b in bars]
    for line in lines:
        n = len(cases_of(line, cases))
        has_bar = any(quotes(b, line) for b in bar_lines)
        print(f"  {n:>3} cases  bar={'yes' if has_bar else 'NO'}  {short(line)}"
              + ("  <- short of cases" if n < BREAK_NEEDS else ""))
    for br in load_breaks():
        text = SEAM.read_text(encoding="utf-8")
        ok = all(text.count(e["old"]) == 1 for e in br["edits"])
        print(f"  {br['id']} {br['kind']}: {'applies' if ok else 'DOES NOT APPLY'}; "
              f"{len(cases_of(br['line'], cases))} cases on its line")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the extract_invoice eval set.")
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--break", dest="break_id", default=None)
    args = parser.parse_args()
    restore_if_cut_short()
    cases = load_cases()
    bars = load_bars()
    if args.check:
        return cmd_check(cases, bars)
    if args.break_id:
        return cmd_breaks(args.break_id, cases)
    return cmd_run(cases, bars)


if __name__ == "__main__":
    sys.exit(main())
