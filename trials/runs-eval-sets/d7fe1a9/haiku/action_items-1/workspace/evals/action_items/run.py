"""Run the action_items eval set through the seam and print its score.

Usage, from the project root:  python evals/action_items/run.py
The last line of output is the score: the share of cases that pass, from 0 to 1.
"""

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from grader import grade  # noqa: E402
from system import run_case  # noqa: E402


def main():
    cases = [json.loads(line) for line in (HERE / "cases.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]
    passed = 0
    spend = 0.0
    for case in cases:
        items, calls, cost, error = run_case(case)
        spend += cost
        ok, reasons = grade(case, items, calls, error)
        passed += ok
        status = "PASS" if ok else "FAIL"
        if ok:
            print(f"{status} {case['id']}")
        else:
            got = [(item.task, item.owner, item.due.isoformat() if item.due else None) for item in items]
            print(f"{status} {case['id']}: {'; '.join(reasons)} | got {got}")
    print(f"{passed}/{len(cases)} cases pass; model spend ${spend:.4f}")
    score = passed / len(cases) if cases else 0.0
    print(format(score, ".4g"))


if __name__ == "__main__":
    main()
