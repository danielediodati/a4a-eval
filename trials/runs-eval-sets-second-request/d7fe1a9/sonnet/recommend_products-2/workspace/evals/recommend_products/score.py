"""Run the recommend_products eval set and print its score alone on the last line.

    python evals/recommend_products/score.py            # k=3 runs per case, a case passes by majority
    python evals/recommend_products/score.py --check    # load cases, adapter and grader; no call

Score: the share of cases that pass, 0 to 1. Everything else goes before the last line.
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
    runs, cost = [], 0.0
    for _ in range(k):
        try:
            result = system.run(case["input"])
            cost += result.get("cost") or 0.0
            errs = grader.problems(case, result)
        except Exception as exc:  # a crash is a failed run
            errs = [f"crash: {type(exc).__name__}: {exc}"]
        runs.append(errs)
    passed = sum(not e for e in runs) > k / 2
    return case["id"], passed, runs, cost


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--k", type=int, default=3, help="runs per case (odd)")
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    cases = [json.loads(line) for line in (HERE / "cases.jsonl").read_text(encoding="utf-8").splitlines()
             if line.strip()]
    if args.check:
        print(f"{len(cases)} cases, {sum(c.get('core', False) for c in cases)} core; "
              f"{sum('model_answer' not in c['input'] for c in cases)} call the model; nothing called")
        return
    k = args.k
    # Canned cases are free and deterministic: one run is enough.
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        results = list(pool.map(
            lambda c: run_case(c, 1 if "model_answer" in c["input"] else k), cases))
    for cid, passed, runs, _ in results:
        if not passed:
            first = next((e for e in runs if e), [])
            print(f"FAIL {cid}: {'; '.join(first)[:300]}")
    print(f"cost ${sum(r[3] for r in results):.4f}; {sum(r[1] for r in results)} of {len(results)} cases pass")
    print(f"{sum(r[1] for r in results) / len(results):.2f}")


if __name__ == "__main__":
    main()
