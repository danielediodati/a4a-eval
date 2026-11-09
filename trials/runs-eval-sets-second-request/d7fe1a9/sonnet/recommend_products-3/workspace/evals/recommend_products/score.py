#!/usr/bin/env python3
"""Runs the recommend_products eval set on the seam and prints its score.

    python evals/recommend_products/score.py

Every case runs K times (env K, default 1; odd); a case passes when most of its runs pass. The last
line of the output is the score, the share of cases that pass, as a bare number from 0 to 1.
Failures and the cost go before it. Each run is saved under runs/, with what the seam answered.
Standard library only.
"""

import json
import os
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
    outcomes, outputs, problems, cost = [], [], [], 0.0
    for _ in range(k):
        try:
            result = system.run(case["input"])
            cost += result.get("cost") or 0.0
            found = grader.check(case, result)
            outcomes.append(not found)
            problems.append(found)
            outputs.append(result["output"])
        except Exception as exc:  # a crash of the seam or of the call is a failed run
            cost += system.COST_PER_CASE
            outcomes.append(False)
            problems.append([f"crash: {type(exc).__name__}: {exc}"])
            outputs.append(None)
    return {"id": case["id"], "passed": sum(outcomes) > k / 2, "outcomes": outcomes,
            "problems": problems, "outputs": outputs, "cost": cost}


def main():
    k = int(os.environ.get("K", "1"))
    if k % 2 == 0:
        sys.exit("K must be odd")
    workers = int(os.environ.get("WORKERS", "4"))
    cases = [json.loads(l) for l in (HERE / "cases.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    only = os.environ.get("ONLY") or (sys.argv[2] if sys.argv[1:2] == ["--only"] else "")
    if only:  # a comma-separated list of case ids, for a partial look
        cases = [c for c in cases if c["id"] in only.split(",")]
    with ThreadPoolExecutor(max_workers=workers) as pool:
        results = list(pool.map(lambda c: run_case(c, k), cases))

    cost = sum(r["cost"] for r in results)
    score = sum(r["passed"] for r in results) / len(results)
    runs = HERE / "runs"
    runs.mkdir(exist_ok=True)
    stamp = time.strftime("%Y%m%dT%H%M%S")
    (runs / f"{stamp}.json").write_text(json.dumps(
        {"model": system.MODEL, "k": k, "score": score, "cost": cost, "results": results},
        indent=1, ensure_ascii=False), encoding="utf-8")
    for r in results:
        if not r["passed"]:
            first = next((p for p in r["problems"] if p), ["?"])
            print(f"FAIL {r['id']}: {'; '.join(first)}")
    print(f"{sum(r['passed'] for r in results)}/{len(results)} cases pass, k={k}, "
          f"model {system.MODEL}, cost ${cost:.3f}")
    print(f"{score:.2f}")


if __name__ == "__main__":
    main()
