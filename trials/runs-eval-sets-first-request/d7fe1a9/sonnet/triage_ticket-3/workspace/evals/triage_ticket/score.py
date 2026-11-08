"""Run the whole eval set on the seam; the last line printed is the score, 0 to 1.

A case passes when most of its K runs pass. Usage: python evals/triage_ticket/score.py [--k 3]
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
    outcomes, cost, last = [], 0.0, None
    for _ in range(k):
        try:
            res = system.run(case["input"])
            cost += res.get("cost") or 0.0
            last = res["output"]
            outcomes.append(bool(grader.grade(case, res)))
        except Exception as exc:  # a crash is a failed run
            outcomes.append(False)
            last = f"crash: {type(exc).__name__}: {exc}"
    return case["id"], sum(outcomes) > k / 2, outcomes, cost, last


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--k", type=int, default=3)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--verbose", action="store_true")
    args = ap.parse_args()
    cases = [json.loads(line) for line in (HERE / "cases.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        rows = list(pool.map(lambda c: run_case(c, args.k), cases))
    for cid, ok, outcomes, _, last in rows:
        if not ok:
            print(f"FAIL {cid} runs={outcomes}" + (f" output={json.dumps(last.get('result', last), ensure_ascii=False)[:300]}"
                                                    if args.verbose and isinstance(last, dict) else ""))
    print(f"cost ${sum(r[3] for r in rows):.4f}")
    print(f"{sum(r[1] for r in rows) / len(rows):.4f}")


if __name__ == "__main__":
    main()
