#!/usr/bin/env python3
"""Run every case of a seam's eval set and print the score alone on the last line.

    python evals/score.py [seam] [--k 3] [--note "..."]

Uses run_evals.py's functions, so the run is saved under <seam>/runs/, logged in log.md, and its cost is
added to spending.json. The score is the mean over k runs of the share of cases that pass.
"""

import argparse
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import run_evals as r  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("seam", nargs="?", default="recommend_products")
    ap.add_argument("--k", type=int, default=3)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--note", default="")
    args = ap.parse_args()
    os.environ.setdefault(r.EVAL_SET_VAR, "cases.jsonl")

    seam_dir = ROOT / args.seam
    sys.path[:0] = [str(seam_dir), str(ROOT)]
    system = r.load_module(seam_dir / "system.py", "seam_system")
    grader = r.load_module(seam_dir / "grader.py", "seam_grader")
    eval_set = r.eval_set_path(seam_dir)
    core, rest = r.load_cases(eval_set)
    spending = r.read_spending(ROOT)
    per_call = r.cost_per_call(system, seam_dir / "runs", system.MODEL)
    estimate = per_call * args.k * (len(core) + len(rest))
    why_not = r.refusal(spending, estimate, f"all {len(core) + len(rest)} cases, k={args.k}")
    if why_not:
        sys.exit(why_not)

    results = r.run_cases(core + rest, system, grader, args.k, args.workers, per_call)
    score, per_run = r.scores(results, args.k)
    settings = {"seam": args.seam, "eval_set": eval_set.name, "k": args.k, "model": system.MODEL,
                "provider": system.PROVIDER, "commit": r.git_commit(ROOT),
                "cases_hash": r.eval_set_hash(eval_set), "grader_hash": r.file_hash(seam_dir / "grader.py")}
    cost = sum(x["cost"] for x in results)
    run_id = r.save_run(ROOT, seam_dir / "runs", settings, "extended", results, score, per_run, args.note,
                        cost=cost, spent=(spending["spent"] + cost) if spending else None)
    r.record_spending(ROOT, spending, run_id, cost)

    print(f"failing: {', '.join(x['id'] for x in results if not x['passed']) or 'none'}")
    print(f"cost {r.money(cost)}; {r.fmt_total(spending)}; run {run_id}")
    print(f"{score:.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
