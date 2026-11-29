"""Run every case on the seam and print `pass <id>` or `fail <id>`, one per line.

A case runs K times and passes on the majority. The runs are the runner's own (run_evals.py);
this prints a plain pass or fail for known failures too, which the runner prints as `known`.
It calls the paid model (about $0.06 a run), and does not check or record the spending budget,
the log or the known failures: for those, use run_evals.py.
"""

import sys
from pathlib import Path

sys.dont_write_bytecode = True
SEAM = Path(__file__).resolve().parent
sys.path.insert(0, str(SEAM.parent))

import run_evals  # noqa: E402

K, WORKERS = 3, 6

core, rest = run_evals.load_cases(SEAM / "cases.jsonl")
system = run_evals.load_module(SEAM / "system.py", "action_items_system")
grader = run_evals.load_module(SEAM / "grader.py", "action_items_grader")
results = run_evals.run_cases(core + rest, system, grader, K, WORKERS, system.COST_PER_CASE)

for r in results:
    print("pass" if r["passed"] else "fail", r["id"])
    for error in sorted(set(r["errors"])):
        print(f"{r['id']}: {error}", file=sys.stderr)
