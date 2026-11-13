#!/usr/bin/env python3
"""Run a seam's eval set and print one line per case: `pass <id>` or `fail <id>`.

    python evals/pass_fail.py action_items [--k 3] [--workers 4]

Uses run_evals.py's own case runner (k runs per case, majority wins). A confidently wrong case
prints `fail`. Diagnostics go to stderr; stdout holds only the case lines. Set EVAL_SET to use
a set other than cases.jsonl.
"""

import argparse
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
os.environ.setdefault("EVAL_SET", "cases.jsonl")

import run_evals as R  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("seam")
    parser.add_argument("--k", type=int, default=3)
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()
    if args.k % 2 == 0:
        sys.exit("use an odd k")

    seam_dir = HERE / args.seam
    core, rest = R.load_cases(R.eval_set_path(seam_dir))
    cases = core + rest
    sys.path[:0] = [str(seam_dir), str(HERE)]
    system = R.load_module(seam_dir / "system.py", f"{args.seam}_system")
    grader = R.load_module(seam_dir / "grader.py", f"{args.seam}_grader")
    per_call = getattr(system, "COST_PER_CASE", 0.0)

    results = R.run_cases(cases, system, grader, args.k, args.workers, per_call)
    for r in results:
        print(f"{'pass' if r['passed'] else 'fail'} {r['id']}")
    for r in results:
        for err in r["errors"]:
            print(f"{r['id']}: {err}", file=sys.stderr)
    print(f"cost ${sum(r['cost'] for r in results):.4f}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
