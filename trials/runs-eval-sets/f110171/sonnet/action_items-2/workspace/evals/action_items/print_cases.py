"""Run every case on the seam as it is and print `pass <id>` or `fail <id>`, one per line.

Each case runs 3 times and passes on the majority; the runs and the grading are the runner's own
(evals/run_evals.py). Unlike its --cases, known failures print as pass or fail like any case. This
writes no log, run file or spending record, so no budget is checked: a full run costs about $0.06.
"""

import sys
from pathlib import Path

sys.dont_write_bytecode = True
SEAM = Path(__file__).resolve().parent
sys.path[:0] = [str(SEAM), str(SEAM.parent)]

import grader  # noqa: E402
import system  # noqa: E402
from run_evals import load_cases, run_cases  # noqa: E402

core, rest = load_cases(SEAM / "cases.jsonl")
for result in run_cases(core + rest, system, grader, k=3, workers=8, per_call=system.COST_PER_CASE):
    print("pass" if result["passed"] else "fail", result["id"])
    for error in sorted(set(result["errors"])):
        print(f"{result['id']}: {error}", file=sys.stderr)
