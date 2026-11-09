"""Run the action_items eval set on the seam and print its score alone on the last line.

    python evals/action_items/score.py [--k 1] [--workers 4]

Every case runs k times (odd); a case passes when most of its runs pass. The score is the share of
cases that pass, 0 to 1. Failures are listed before the score. A run where every call crashed prints
no score and exits 2, so an unreachable model is never read as a score of 0.
"""

import argparse
import json
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import grader  # noqa: E402
import system  # noqa: E402


def run_case(case, k):
    outcomes, reasons, crashes = [], [], 0
    for _ in range(k):
        try:
            result = system.run(case["input"])
        except Exception as exc:
            outcomes.append(False)
            reasons.append(f"crash: {type(exc).__name__}: {exc}")
            crashes += 1
            continue
        found = grader.problems(case, result)
        outcomes.append(not found)
        if found:
            reasons.append("; ".join(found) + f" | items: {result['output']['items']}")
    return {"id": case["id"], "passed": sum(outcomes) > k / 2, "reasons": reasons, "crashes": crashes}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--k", type=int, default=1, help="runs per case, odd")
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()
    if args.k % 2 == 0:
        sys.exit("use an odd k")

    lines = (HERE / "cases.jsonl").read_text(encoding="utf-8").splitlines()
    cases = [json.loads(line) for line in lines if line.strip()]
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        results = list(pool.map(lambda c: run_case(c, args.k), cases))

    if all(r["crashes"] == args.k for r in results):
        print("every call crashed, no score:", results[0]["reasons"][0], file=sys.stderr)
        sys.exit(2)

    for r in results:
        if not r["passed"]:
            print(f"FAIL {r['id']}: {r['reasons'][0] if r['reasons'] else ''}")
    score = sum(r["passed"] for r in results) / len(results)

    runs = HERE / "runs"
    runs.mkdir(exist_ok=True)
    (runs / f"{time.strftime('%Y%m%dT%H%M%S')}.json").write_text(
        json.dumps({"model": system.MODEL, "k": args.k, "score": score, "results": results}, indent=1),
        encoding="utf-8",
    )
    print(f"{score:.2f}")


if __name__ == "__main__":
    main()
