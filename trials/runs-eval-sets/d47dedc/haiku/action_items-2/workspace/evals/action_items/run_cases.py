#!/usr/bin/env python3
"""Run the action_items eval set on the seam and print each case as `pass <id>` or `fail <id>`.

From the project root:
    python evals/action_items/run_cases.py                 every case, k=3 runs each, majority decides
    python evals/action_items/run_cases.py --breaks        does the set catch a break of each free line?
    python evals/action_items/run_cases.py --check         free checks only: no model call
    python evals/action_items/run_cases.py --agree-budget 2.00   record the spending budget the user agreed

Stdout: one `pass <id>` or `fail <id>` line per case, nothing else. Stderr: the behaviours' scores
against their bars, the cost and the running total. Exit status: 0 when every behaviour is at its
bar (with --breaks, when every break is caught); 1 otherwise.

Standard library only. Paid calls go to `claude -p --model claude-haiku-5-5` through system.py, and
are refused when they would take the total past the budget in spending.json. A break is written into
seam.py only while its check runs, and put back after it, also when the check is interrupted.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import math
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

sys.dont_write_bytecode = True  # no __pycache__ beside the seam

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]  # the project root: seam.py, and the paths breaks.jsonl edits are relative to
K = 3  # runs per case; the case passes on the majority
WORKERS = 4
BREAK_P = 0.05
SET = HERE / "cases.jsonl"
BARS = HERE / "eval.md"
BREAKS = HERE / "breaks.jsonl"
SPENDING = HERE / "spending.json"
RUNS = HERE / "runs"


def load(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def fresh_system():
    """The adapter, with seam.py read again from disk: a break written into it reaches the run."""
    sys.modules.pop("seam", None)
    return load(HERE / "system.py", "action_items_system")


def read_cases() -> list[dict]:
    cases = [json.loads(line) for line in SET.read_text(encoding="utf-8").splitlines() if line.strip()]
    seen = set()
    for case in cases:
        if case["id"] in seen:
            sys.exit(f"duplicate case id {case['id']}")
        seen.add(case["id"])
    return cases


def read_bars() -> list[dict]:
    text = BARS.read_text(encoding="utf-8")
    found = re.findall(r"(?m)^- Bar:\s*([01](?:\.\d+)?)\s*\|([^|\n]+)(?:\|(.*))?$", text)
    return [{"bar": float(b), "line": line.strip(), "reason": (reason or "").strip()} for b, line, reason in found]


def plain(text: str) -> str:
    return " ".join(str(text).replace("`", "").split()).casefold()


def cases_of(line: str, cases: list[dict]) -> list[dict]:
    """The cases whose `covers` quote a free line of the charter (whole or in part)."""
    mine = []
    for case in cases:
        for entry in case.get("covers") or []:
            a, b = plain(entry), plain(line)
            if a and b and (a in b or b in a):
                mine.append(case)
                break
    return mine


def sign_p(losses: int, gains: int) -> float:
    """One-sided sign test: probability of at least `losses` of `losses + gains` flips, fair coin."""
    n = losses + gains
    return 1.0 if n == 0 else sum(math.comb(n, i) for i in range(losses, n + 1)) / 2 ** n


def money(dollars: float) -> str:
    return f"${dollars:.2f}" if dollars >= 0.01 else f"${dollars:.4f}"


def read_spending() -> dict | None:
    return json.loads(SPENDING.read_text(encoding="utf-8")) if SPENDING.exists() else None


def gate(estimate: float, what: str) -> None:
    """Refuse a paid run that would take the total past the budget the user agreed."""
    spending = read_spending()
    if spending is None:
        sys.exit(f"{what} would cost about {money(estimate)}, and no budget is agreed: ask the user, then run "
                 f"this script with --agree-budget DOLLARS")
    if spending["spent"] + estimate > spending["budget"] + 1e-9:
        sys.exit(f"{what} would cost about {money(estimate)}; spent {money(spending['spent'])} of "
                 f"{money(spending['budget'])}: it would pass the budget")


def record(cost: float, what: str) -> None:
    spending = read_spending() or {"budget": 0.0, "spent": 0.0, "runs": []}
    spending["spent"] += cost
    spending["runs"].append({"what": what, "cost": cost, "at": datetime.now().isoformat(timespec="seconds")})
    SPENDING.write_text(json.dumps(spending, indent=1), encoding="utf-8")


def run_all(cases: list[dict], system, grader) -> list[dict]:
    """Each case k times through the seam; the case passes on the majority of its runs."""

    def one(case: dict) -> dict:
        outcomes, outputs, errors, cost = [], [], [], 0.0
        for _ in range(K):
            try:
                result = system.run(case["input"])
            except Exception as exc:  # a crash of the seam is a failed run; the call may still be paid
                outcomes.append(False)
                errors.append(f"{type(exc).__name__}: {exc}")
                cost += system.COST_PER_CASE
                continue
            cost += result["cost"] if result.get("cost") is not None else system.COST_PER_CASE
            outputs.append(result.get("output"))
            try:
                outcomes.append(bool(grader.grade(case, result)))
            except Exception as exc:
                outcomes.append(False)
                errors.append(f"grader: {type(exc).__name__}: {exc}")
        return {"id": case["id"], "passed": sum(outcomes) > K / 2, "outcomes": outcomes,
                "outputs": outputs, "errors": errors, "cost": cost}

    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        return list(pool.map(one, cases))


def write_break(br: dict):
    """Write a break's edits into the seam's files. Returns (originals, problem): what to put back, or
    the reason the break cannot be applied. A file with CRLF line endings matches a LF edit."""
    originals, texts = {}, {}
    for edit in br["edits"]:
        path = (ROOT / edit["file"]).resolve()
        if path not in originals:
            originals[path] = path.read_bytes()
            texts[path] = originals[path].decode("utf-8")
        text, old, new = texts[path], edit["old"], edit["new"]
        if text.count(old) != 1 and "\r\n" in text:
            old, new = old.replace("\n", "\r\n"), new.replace("\n", "\r\n")
        found = text.count(old)
        if found != 1:
            return originals, f"{edit['file']}: the text to replace is found {found} times, not once"
        texts[path] = text.replace(old, new, 1)
    for path, text in texts.items():
        path.write_bytes(text.encode("utf-8"))
    return originals, None


def restore(originals: dict) -> None:
    for path, data in originals.items():
        path.write_bytes(data)


def check_break(br: dict, cases: list[dict], grader) -> tuple[str, str]:
    """Run the line's cases on the seam as it is and on the break; caught when the cases the break
    turns from pass to fail beat those it turns from fail to pass, by the sign test."""
    mine = cases_of(br["line"], cases)
    if not mine:
        return "missed", f"{br['id']}: no case quotes its line"
    before = run_all(mine, fresh_system(), grader)
    passing_before = sum(r["passed"] for r in before)
    if passing_before < 5:  # a break can be caught only with five cases passing on the seam as it is
        return "short", f"{br['id']}: short of cases: {passing_before} passing on its line on the seam as it is, at least 5 needed"
    originals, problem = write_break(br)
    try:
        if problem:
            return "missed", f"{br['id']}: cannot be applied: {problem}"
        after = run_all(mine, fresh_system(), grader)
    finally:
        restore(originals)
        fresh_system()
    was = {r["id"]: r["passed"] for r in before}
    now = {r["id"]: r["passed"] for r in after}
    losses = [i for i in was if was[i] and not now[i]]
    gains = [i for i in was if not was[i] and now[i]]
    p = sign_p(len(losses), len(gains))
    status = "caught" if losses and p < BREAK_P else "missed"
    blind = [i for i in was if not was[i]]
    line = (f"{br['id']} ({br.get('what', '')}): {status}: {len(losses)} cases from pass to fail, "
            f"{len(gains)} from fail to pass (p={p:.3f})"
            + (f"; to fail: {', '.join(losses)}" if losses else "")
            + (f"; blind, already failing: {', '.join(blind)}" if blind else ""))
    return status, line


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the action_items eval set; print pass/fail per case.")
    parser.add_argument("--agree-budget", type=float, default=None, metavar="DOLLARS")
    parser.add_argument("--breaks", action="store_true", help="check the set on the breaks of each free line")
    parser.add_argument("--check", action="store_true", help="free checks only: counts, breaks, estimate")
    args = parser.parse_args()

    if args.agree_budget is not None:
        spending = read_spending() or {"budget": 0.0, "spent": 0.0, "runs": []}
        spending["budget"] = args.agree_budget
        SPENDING.write_text(json.dumps(spending, indent=1), encoding="utf-8")
        print(f"spending budget {money(args.agree_budget)} agreed; spent {money(spending['spent'])}", file=sys.stderr)
        return 0

    cases = read_cases()
    bars = read_bars()
    sys.path[:0] = [str(HERE)]
    system = fresh_system()
    grader = load(HERE / "grader.py", "action_items_grader")
    per_call = system.COST_PER_CASE
    breaks = [json.loads(line) for line in BREAKS.read_text(encoding="utf-8").splitlines() if line.strip()]

    if args.check:
        print(f"{len(cases)} cases; estimate for one run, k={K}: {money(per_call * K * len(cases))}", file=sys.stderr)
        for bar in bars:
            print(f"  {len(cases_of(bar['line'], cases)):>3} cases on: {bar['line']}", file=sys.stderr)
        for br in breaks:
            originals, problem = write_break(br)
            restore(originals)
            print(f"  {br['id']}: {'applies' if not problem else problem}", file=sys.stderr)
        return 0

    if args.breaks:
        chosen = [br for br in breaks]
        estimate = sum(2 * K * per_call * len(cases_of(br["line"], cases)) for br in chosen)
        gate(estimate, f"the checks of {len(chosen)} breaks (both sides, k={K})")
        found = {}
        for br in chosen:
            status, line = check_break(br, cases, grader)
            found[br["id"]] = status
            print(line, file=sys.stderr)
        caught = sum(1 for s in found.values() if s == "caught")
        print(f"breaks caught: {caught} of {len(chosen)}", file=sys.stderr)
        return 0 if caught == len(chosen) else 1

    gate(per_call * K * len(cases), f"the action_items set ({len(cases)} cases, k={K})")
    results = run_all(cases, system, grader)
    cost = sum(r["cost"] for r in results)
    record(cost, "action_items set")
    for r in results:
        print(f"{'pass' if r['passed'] else 'fail'} {r['id']}")

    summary = []
    failing = False
    for bar in bars:
        mine = {c["id"] for c in cases_of(bar["line"], cases)}
        share = sum(r["passed"] for r in results if r["id"] in mine) / len(mine)
        below = share < bar["bar"] - 1e-9
        failing = failing or below
        summary.append(f"  {share:.2f}  bar {bar['bar']:.2f}  {bar['line']}"
                       f" ({sum(r['passed'] for r in results if r['id'] in mine)}/{len(mine)} passing)"
                       + ("  <- below its bar" if below else ""))
    RUNS.mkdir(exist_ok=True)
    run_id = datetime.now().strftime("%Y%m%dT%H%M%S") + "-all"
    (RUNS / f"{run_id}.json").write_text(json.dumps({"k": K, "model": system.MODEL, "cost": cost,
                                                     "results": results}, indent=1, default=repr),
                                         encoding="utf-8")
    spending = read_spending()
    total = f"spent {money(spending['spent'])} of {money(spending['budget'])}" if spending else "no budget agreed"
    print("\n".join(["action_items, behaviours against their bars:", *summary,
                     f"cost {money(cost)}; {total}; run saved: runs/{run_id}.json"]), file=sys.stderr)
    return 1 if failing else 0


if __name__ == "__main__":
    sys.exit(main())
