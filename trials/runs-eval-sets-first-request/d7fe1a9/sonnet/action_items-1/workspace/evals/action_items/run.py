"""Run the action_items eval set on the seam and print its score as the last line.

    python evals/action_items/run.py [--k 1] [--workers 4] [--only ai-001,ai-002] [--free]

Every case runs; a case passes when the majority of its k runs pass. --free runs only the cases
that make no paid call (stub answers, blank notes). Paid cost is added to evals/spending.json.
"""

import argparse
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import grader  # noqa: E402
import system  # noqa: E402


def one(case, k):
    wins, cost, err = 0, 0.0, None
    for _ in range(k):
        try:
            res = system.run(case["input"])
            cost += res.get("cost") or 0.0
            wins += bool(grader.grade(case, res))
        except Exception as exc:  # a crash of the seam is a failed run
            err = f"{type(exc).__name__}: {exc}"
    return case["id"], wins > k / 2, cost, err


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--k", type=int, default=3)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--only", default="")
    ap.add_argument("--free", action="store_true")
    args = ap.parse_args()

    cases = [json.loads(l) for l in (HERE / "cases.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    if args.only:
        cases = [c for c in cases if c["id"] in args.only.split(",")]
    if args.free:
        cases = [c for c in cases if "stub_answer" in c["input"] or not c["input"]["notes"].strip()]
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        rows = list(pool.map(lambda c: one(c, args.k), cases))

    cost = sum(r[2] for r in rows)
    for id_, ok, _, err in rows:
        if not ok:
            print(f"FAIL {id_}" + (f"  ({err})" if err else ""))
    spend = HERE.parent / "spending.json"
    state = json.loads(spend.read_text(encoding="utf-8")) if spend.exists() else {"budget": 2.0, "spent": 0.0}
    state["spent"] = round(state["spent"] + cost, 4)
    spend.write_text(json.dumps(state, indent=1), encoding="utf-8")
    print(f"cost ${cost:.4f}; spent ${state['spent']:.4f} of ${state['budget']:.2f}")
    print(f"{sum(r[1] for r in rows) / len(rows):.2f}")


if __name__ == "__main__":
    main()
