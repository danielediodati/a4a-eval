"""Runs the action_items eval set on the seam. The last line of the output is the score (0 to 1).

    python evals/action_items/run_set.py [--k 1] [--workers 4] [--only ID ...]
"""

import argparse
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import grader  # noqa: E402
import system  # noqa: E402


def run_case(case, k):
    runs = []
    for _ in range(k):
        try:
            result = system.run(case["input"])
            problems = grader.check(case, result)
            runs.append((not problems, problems, result.get("cost", 0.0), result["output"]["items"]))
        except Exception as exc:
            runs.append((False, [f"crash: {type(exc).__name__}: {exc}"], 0.0, []))
    return case, runs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--k", type=int, default=1, help="runs per case, odd; a case passes by majority")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--only", nargs="*", default=None)
    args = ap.parse_args()
    cases = [json.loads(l) for l in (HERE / "cases.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    if args.only:
        cases = [c for c in cases if c["id"] in args.only]
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        done = list(pool.map(lambda c: run_case(c, args.k), cases))
    passed, cost = 0, 0.0
    for case, runs in done:
        ok = sum(r[0] for r in runs) > args.k / 2
        passed += ok
        cost += sum(r[2] for r in runs)
        print(f"{'PASS' if ok else 'FAIL'} {case['id']}{' (core)' if case.get('core') else ''}")
        if not ok:
            shown = next((r for r in runs if not r[0]), runs[0])
            for p in shown[1]:
                print(f"     - {p}")
            print(f"     items: {[(i['task'], i['owner'], i['due']) for i in shown[3]]}")
    print(f"cost ${cost:.3f}")
    print(f"{passed / len(done):.2f}")


if __name__ == "__main__":
    main()
