"""Run the action_items eval set through the seam, with claude-haiku-5-5.

    python evals/action_items/run_cases.py            # every case: prints "pass <id>" / "fail <id>"
    python evals/action_items/run_cases.py --core     # only the core cases
    python evals/action_items/run_cases.py --break all            # check every break (summary on stdout)
    python evals/action_items/run_cases.py --break break-owner    # check one break

Each case runs K times; it passes when a majority of its runs pass.
Diagnostics go to stderr; stdout carries only the per-case lines (or break verdicts).
The seam's code is never written to: a break patches the prompt in memory.
"""

import argparse
import json
import math
import os
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))

import seam  # noqa: E402  (the seam under test)
from grader import grade  # noqa: E402

MODEL = "claude-haiku-5-5"
K = 3
SPEND_CAP_USD = 1.50  # the user approved up to $2 of paid calls; stop well short of it
CLAUDE = shutil.which("claude") or "claude"
SPENT = 0.0


class BudgetExceeded(Exception):
    pass


def call_model(prompt: str) -> str:
    """The seam's model: claude -p with the given model and no tools."""
    global SPENT
    if SPENT > SPEND_CAP_USD:
        raise BudgetExceeded(f"spent ${SPENT:.4f}, above the cap ${SPEND_CAP_USD}")
    proc = subprocess.run(
        [CLAUDE, "-p", "--model", MODEL, "--tools", "", "--no-session-persistence",
         "--output-format", "json", "--max-budget-usd", "0.05"],
        input=prompt.encode("utf-8"),
        capture_output=True,
        timeout=300,
    )
    data = json.loads(proc.stdout.decode("utf-8") or "{}")
    SPENT += float(data.get("total_cost_usd", 0.0))
    if proc.returncode != 0 or data.get("is_error"):
        raise RuntimeError(f"claude failed: {proc.stderr.decode('utf-8', 'replace')[:300]}")
    return data["result"]


def run_once(case: dict, model=call_model):
    items = seam.extract_action_items(
        case["notes"],
        case["attendees"],
        seam.date.fromisoformat(case["meeting_date"]),
        model,
    )
    return grade(case, items)  # None when passing


def run_case(case: dict):
    """Return (passed, reasons_of_failing_runs)."""
    passes, reasons = 0, []
    for _ in range(K):
        try:
            reason = run_once(case)
        except BudgetExceeded:
            raise
        except Exception as exc:  # a crash or a model error counts as a failed run
            reason = f"error: {exc}"
        if reason is None:
            passes += 1
        else:
            reasons.append(reason)
    return passes * 2 > K, reasons


def load_cases(only_core: bool):
    cases = [json.loads(line) for line in (HERE / "cases.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]
    return [c for c in cases if c.get("core") or not only_core]


def sign_test_p(worse: int, better: int) -> float:
    """One-sided p-value: chance of at least `worse` of the changed cases going pass to fail by luck."""
    n = worse + better
    return sum(math.comb(n, i) for i in range(worse, n + 1)) / 2 ** n


def check_break(brk: dict, cases: list) -> None:
    prompt_before = seam.PROMPT
    if brk["find"] not in prompt_before:
        raise SystemExit(f"break {brk['id']}: its text is not in the seam's PROMPT; write it again")
    lines = [c for c in cases if c["behaviour"] == brk["behaviour"]]
    base = {c["id"]: run_case(c)[0] for c in lines}
    seam.PROMPT = prompt_before.replace(brk["find"], brk["replace"], 1)
    try:
        broken = {c["id"]: run_case(c)[0] for c in lines}
    finally:
        seam.PROMPT = prompt_before
    worse = sum(1 for c in lines if base[c["id"]] and not broken[c["id"]])
    better = sum(1 for c in lines if not base[c["id"]] and broken[c["id"]])
    p = sign_test_p(worse, better) if worse + better else 1.0
    verdict = "caught" if worse >= 3 and p <= 0.05 else "missed"
    print(f"{verdict} {brk['id']} cases={len(lines)} pass_to_fail={worse} fail_to_pass={better} p={p:.4f}", flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--core", action="store_true", help="run only the core cases")
    parser.add_argument("--break", dest="brk", help="check one break id, or 'all'")
    args = parser.parse_args()
    cases = load_cases(args.core)
    try:
        if args.brk:
            breaks = [json.loads(l) for l in (HERE / "breaks.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
            for brk in breaks:
                if args.brk in ("all", brk["id"]):
                    check_break(brk, cases)
        else:
            for case in cases:
                passed, reasons = run_case(case)
                print(f"{'pass' if passed else 'fail'} {case['id']}", flush=True)
                if reasons:
                    print(f"  {case['id']}: {ascii(reasons[0])}", file=sys.stderr)
    except BudgetExceeded as exc:
        print(f"stopped: {exc}", file=sys.stderr)
        sys.exit(2)
    finally:
        print(f"spent ${SPENT:.4f}", file=sys.stderr)


if __name__ == "__main__":
    main()
