#!/usr/bin/env python3
"""Run the eval set on the seam and print `pass <id>` or `fail <id>`, one case per line.

Each case runs 3 times and passes on the majority. Calls paid models. Writes nothing in evals/.
Exits 1 when a call or the grader failed: those cases' lines are not a verdict on the seam.
"""

import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path[:0] = [str(HERE), str(ROOT)]

import run_evals  # noqa: E402

K = 3
WORKERS = 6


def main() -> int:
    core, rest = run_evals.load_cases(HERE / "cases.jsonl")
    system = run_evals.load_module(HERE / "system.py", "recommend_products_system")
    grader = run_evals.load_module(HERE / "grader.py", "recommend_products_grader")
    results = run_evals.run_cases(core + rest, system, grader, K, WORKERS, system.COST_PER_CASE)
    for result in results:
        print(f"{'pass' if result['passed'] else 'fail'} {result['id']}")
    errors = [(r["id"], e) for r in results for e in r["errors"]]
    for case_id, error in errors:
        print(f"error in {case_id}: {error}", file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
