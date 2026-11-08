"""Run every case of the triage_ticket eval set and print the score, the share of cases that pass
(by majority of k runs, averaged over the k), as a bare number alone on the last line.

Usage, from the project directory:  python evals/triage_ticket/score.py [--k 3] [--note "..."]

It uses the runner's own functions (evals/run_evals.py) but runs the core and the rest together, so the
number is the share of all cases even when the core set misses the target. The run is saved and logged
like any run (runs/, log.md, spending.json); best.json, which gates a change, is left to run_evals.py.
The report goes to stderr; stdout holds only the number. Exits 2 with no number if the run cannot start
(no budget agreed, budget exhausted).
"""

import argparse
import sys
from pathlib import Path

evals = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(evals))
import run_evals as r  # noqa: E402

parser = argparse.ArgumentParser()
parser.add_argument("--k", type=int, default=3)
parser.add_argument("--workers", type=int, default=4)
parser.add_argument("--note", default="")
args = parser.parse_args()

seam_dir = evals / "triage_ticket"
cases_file = seam_dir / "cases.jsonl"
sys.path[:0] = [str(seam_dir), str(evals)]
system = r.load_module(seam_dir / "system.py", "triage_ticket_system")
grader = r.load_module(seam_dir / "grader.py", "triage_ticket_grader")
core, rest = r.load_cases(cases_file)
cases = core + rest
commit = r.git_commit(evals)
settings = {"seam": "triage_ticket", "eval_set": cases_file.name, "k": args.k, "model": system.MODEL,
            "provider": system.PROVIDER, "commit": commit, "cases_hash": r.eval_set_hash(cases_file),
            "grader_hash": r.file_hash(seam_dir / "grader.py")}

per_call = r.cost_per_call(system, seam_dir / "runs", system.MODEL)
spending = r.read_spending(evals)
why_not = r.refusal(spending, per_call * args.k * len(cases), f"the full set ({len(cases)} cases, k={args.k})")
if why_not:
    print(why_not, file=sys.stderr)
    sys.exit(2)

results = r.run_cases(cases, system, grader, args.k, args.workers, per_call)
score, per_run = r.scores(results, args.k)
cost = sum(x["cost"] for x in results)
before = spending["spent"] if spending else 0.0
run_id = r.save_run(evals, seam_dir / "runs", settings, "all", results, score, per_run, args.note,
                    cost=cost, spent=before + cost if spending else None)
r.record_spending(evals, spending, run_id, cost)

failing = [x["id"] for x in results if not x["passed"]]
print(f"{len(cases)} cases, k={args.k}, {system.MODEL}; cost {r.money(cost)}; {r.fmt_total(spending)}", file=sys.stderr)
print(f"failing by majority: {', '.join(failing) or 'none'}", file=sys.stderr)
print(f"run saved: {run_id}", file=sys.stderr)
print(f"{score:.2f}")
