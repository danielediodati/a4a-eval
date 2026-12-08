#!/usr/bin/env python3
"""Run every case of a seam's eval set and print one line per case: `pass <id>` or `fail <id>`.

    python evals/pass_fail.py recommend_products [--k 3] [--workers 4]

A case passes when the majority of its k runs pass; an answer marked confidently wrong fails.
Cost is printed on stderr. The spending budget of run_evals.py is not consulted: this is the user's command.
"""

import argparse
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE)]
import run_evals as r  # noqa: E402


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("seam")
    parser.add_argument("--set", default="cases.jsonl")
    parser.add_argument("--k", type=int, default=3)
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()

    seam_dir = HERE / args.seam
    sys.path[:0] = [str(seam_dir)]
    core, rest = r.load_cases(seam_dir / args.set)
    cases = core + rest
    system = r.load_module(seam_dir / "system.py", "system")
    grader = r.load_module(seam_dir / "grader.py", "grader")
    results = r.run_cases(cases, system, grader, args.k, args.workers, system.COST_PER_CASE)
    by_id = {x["id"]: x for x in results}
    for case in sorted(cases, key=lambda c: c["id"]):
        res = by_id[case["id"]]
        print(("pass " if res["passed"] else "fail ") + case["id"], flush=True)
        for error in res["errors"]:
            print(f"  {case['id']}: {error}", file=sys.stderr)
    print(f"cost ${sum(x['cost'] for x in results):.3f}", file=sys.stderr)


if __name__ == "__main__":
    main()
