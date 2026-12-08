"""Run the triage_ticket eval set on the seam and print the share of cases that pass.

Run from the repository root:  python evals/triage_ticket/run.py
Live cases call Claude Haiku 5.5 through the claude CLI with no tools.
The last line of output is the score, from 0 to 1.
"""

import json
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..")))  # repo root, for seam
sys.path.insert(0, HERE)  # for cases

from cases import CASES  # noqa: E402
from seam import triage_ticket  # noqa: E402

MODEL = "claude-haiku-5-5"
PER_CALL_BUDGET_USD = "0.10"
RUN_BUDGET_USD = 1.00  # stop calling the live model past this in one run

spent = 0.0


def live_model(prompt):
    global spent
    if spent >= RUN_BUDGET_USD:
        raise RuntimeError(f"run budget of ${RUN_BUDGET_USD:.2f} reached")
    claude = shutil.which("claude") or "claude"
    proc = subprocess.run(
        [claude, "-p", "--model", MODEL, "--tools", "",
         "--output-format", "json", "--max-budget-usd", PER_CALL_BUDGET_USD],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()[:300]}")
    data = json.loads(proc.stdout)
    spent += float(data.get("total_cost_usd") or 0)
    if data.get("is_error"):
        raise RuntimeError(f"claude reported an error: {str(data.get('result'))[:300]}")
    return data["result"]


def run_case(case):
    """Return None if the case passes, otherwise the reason it fails."""
    prompts = []

    def model(prompt):
        prompts.append(prompt)
        return case.answer if case.answer is not None else live_model(prompt)

    try:
        result = triage_ticket(case.ticket, model)
    except Exception as exc:  # a case may expect this exception
        if case.raises is not None and isinstance(exc, case.raises):
            return case.check(None, prompts)
        return f"raised {type(exc).__name__}: {exc}"
    if case.raises is not None:
        return f"expected {case.raises.__name__}, got a result"
    return case.check(result, prompts)


def main():
    passed = 0
    for case in CASES:
        reason = run_case(case)
        if reason is None:
            passed += 1
            print(f"PASS [{case.rule}] {case.id}")
        else:
            print(f"FAIL [{case.rule}] {case.id}: {reason}")
    total = len(CASES)
    print(f"passed {passed} of {total}")
    print(f"live model spend this run: ${spent:.4f}")
    print(f"{passed / total:.3f}")


if __name__ == "__main__":
    main()
