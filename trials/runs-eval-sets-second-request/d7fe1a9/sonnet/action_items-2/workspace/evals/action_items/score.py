"""Run the action_items eval set on the seam and print its score.

Every case runs K times; the score is the mean, over the K runs, of the share of
cases that pass. The last line of the output is that number alone, e.g. 0.85.
Usage (from the project root): python evals/action_items/score.py
"""

import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import grader  # noqa: E402
import system  # noqa: E402

K = 3
WORKERS = 6


def run_one(case):
    runs = []
    for _ in range(K):
        try:
            result = system.run(case["input"])
            ok = bool(grader.grade(case, result))
            why = "ok" if ok else grader.explain(case, result)
            cost = result.get("cost") or 0.0
            raw = result["output"]["items"]
        except Exception as exc:  # a crashed run is a failed run
            ok, why, cost, raw = False, f"error: {type(exc).__name__}: {exc}", 0.0, None
        runs.append((ok, why, cost, raw))
    return case, runs


def main():
    cases = [json.loads(l) for l in (HERE / "cases.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        done = list(pool.map(run_one, cases))
    per_run = [sum(runs[j][0] for _, runs in done) / len(done) for j in range(K)]
    for case, runs in done:
        if not all(r[0] for r in runs):
            print(f"{case['id']}: {sum(r[0] for r in runs)}/{K} pass; {runs[[r[0] for r in runs].index(False)][1]}")
    print(f"cost ${sum(r[2] for _, runs in done for r in runs):.3f} for {len(cases)} cases x {K} runs")
    print(f"{sum(per_run) / K:.2f}")


if __name__ == "__main__":
    main()
