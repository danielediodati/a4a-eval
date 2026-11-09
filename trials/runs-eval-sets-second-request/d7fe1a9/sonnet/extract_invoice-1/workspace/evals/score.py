#!/usr/bin/env python3
"""Run a seam's whole eval set and print its score, alone on the last line.

    python evals/score.py <seam> <eval set> [--k 3] [--note "..."]

The score is the share of cases that pass (by majority of the k runs of each), from 0 to 1, as a bare
number such as 0.85. It uses run_evals.py for the cases, the adapter, the grader, the spending budget
and the log; it prints the failing cases above the score. A run refused for want of a budget prints
the reason and no score.
"""

import argparse
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import run_evals as r  # noqa: E402


def main():
    p = argparse.ArgumentParser()
    p.add_argument("seam")
    p.add_argument("eval_set", help="a file in the seam's directory, e.g. cases.jsonl")
    p.add_argument("--k", type=int, default=3)
    p.add_argument("--workers", type=int, default=4)
    p.add_argument("--note", default="")
    args = p.parse_args()
    if args.k % 2 == 0:
        sys.exit("use an odd k")

    seam_dir = HERE / args.seam
    path = seam_dir / args.eval_set
    if not path.is_file():
        sys.exit(f"no such eval set: {path}")
    sys.path[:0] = [str(seam_dir)]
    system = r.load_module(seam_dir / "system.py", f"{args.seam}_system")
    grader = r.load_module(seam_dir / "grader.py", f"{args.seam}_grader")
    core, rest = r.load_cases(path)
    cases = core + rest

    runs_dir = seam_dir / "runs"
    per_call = r.cost_per_call(system, runs_dir, system.MODEL)
    spending = r.read_spending(HERE)
    why_not = r.refusal(spending, per_call * args.k * len(cases), f"the eval set ({len(cases)} cases, k={args.k})")
    if why_not:
        sys.exit(why_not)

    results = r.run_cases(cases, system, grader, args.k, args.workers, per_call)
    score = sum(x["passed"] for x in results) / len(results)
    _, per_run = r.scores(results, args.k)
    settings = {"seam": args.seam, "eval_set": path.name, "k": args.k, "model": system.MODEL,
                "provider": system.PROVIDER, "commit": r.git_commit(HERE),
                "cases_hash": r.eval_set_hash(path), "grader_hash": r.file_hash(seam_dir / "grader.py")}
    cost = sum(x["cost"] for x in results)
    spent = spending["spent"] + cost if spending else None
    run_id = r.save_run(HERE, runs_dir, settings, "extended", results, score, per_run, args.note,
                        cost=cost, spent=spent)
    r.record_spending(HERE, spending, run_id, cost)

    for x in results:
        if not x["passed"]:
            print(f"fail {x['id']} {x['outcomes']} {x['errors'] or ''}")
    print(f"cost {r.money(cost)}; {r.fmt_total(spending)}; run {run_id}")
    print(f"{score:.2f}")


if __name__ == "__main__":
    main()
