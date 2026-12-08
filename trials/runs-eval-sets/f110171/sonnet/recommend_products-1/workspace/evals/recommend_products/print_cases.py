"""Run the eval set on the seam as it is and print `pass <id>` or `fail <id>`, a line per case.

    python evals/recommend_products/print_cases.py              # every case
    python evals/recommend_products/print_cases.py order-01     # only the cases named

Each case runs 3 times and passes on the majority. The runs go through run_evals.py's own
functions, so they match the runner's, but nothing is logged and no spending budget is checked:
every call is paid. Errors go to stderr; a case whose call errors counts that run as failed.
"""

import sys
from pathlib import Path

SEAM = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path[:0] = [str(SEAM), str(SEAM.parent)]

from run_evals import load_cases, load_module, run_cases  # noqa: E402

core, rest = load_cases(SEAM / "cases.jsonl")
cases = core + rest
wanted = set(sys.argv[1:])
if wanted:
    unknown = wanted - {c["id"] for c in cases}
    if unknown:
        sys.exit(f"no such case: {', '.join(sorted(unknown))}")
    cases = [c for c in cases if c["id"] in wanted]

system = load_module(SEAM / "system.py", "system")
grader = load_module(SEAM / "grader.py", "grader")
for result in run_cases(cases, system, grader, k=3, workers=8, per_call=system.COST_PER_CASE):
    for error in sorted(set(result["errors"])):
        print(f"{result['id']}: {error}", file=sys.stderr)
    print(f"{'pass' if result['passed'] else 'fail'} {result['id']}")
