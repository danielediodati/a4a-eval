"""Runs the eval set on the seam and prints one line per case: `pass <id>` or `fail <id>`.

    python evals/recommend_products/report.py            # every case, k runs each, majority decides

A case passes when most of its k runs pass. A run that crashes counts as a failed run. The cost of the
calls is added to evals/spending.json (budget 2.00 dollars, agreed with the user); a run that would
pass the budget does not start. Diagnostics go to stderr, so stdout holds only the case lines.
"""

import argparse
import importlib.util
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
LEDGER = HERE.parent / "spending.json"
BUDGET = 2.00


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def read_cases():
    lines = (HERE / "cases.jsonl").read_text(encoding="utf-8").splitlines()
    return [json.loads(line) for line in lines if line.strip()]


def run_case(case, system, grader, k):
    outcomes, cost, errors, outputs = [], 0.0, [], []
    for _ in range(k):
        try:
            result = system.run(case["input"])
        except Exception as exc:  # a crash of the seam is a failed run
            outcomes.append(False)
            errors.append(f"{type(exc).__name__}: {exc}")
            cost += 0.0006
            continue
        cost += result.get("cost") or 0.0
        outputs.append([[p["id"], p["reason"]] for p in result["output"]])
        outcomes.append(bool(grader.grade(case, result)))
    return {"id": case["id"], "passed": sum(outcomes) > k / 2, "outcomes": outcomes,
            "cost": cost, "errors": errors, "outputs": outputs}


def run_all(cases, k, workers):
    sys.path[:0] = [str(HERE)]
    system = load(HERE / "system.py", "rp_system")
    grader = load(HERE / "grader.py", "rp_grader")
    with ThreadPoolExecutor(max_workers=workers) as pool:
        return list(pool.map(lambda c: run_case(c, system, grader, k), cases))


def spent():
    return json.loads(LEDGER.read_text())["spent"] if LEDGER.exists() else 0.0


def add_spent(cost):
    LEDGER.write_text(json.dumps({"budget": BUDGET, "spent": spent() + cost}, indent=1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--k", type=int, default=3)
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--ids", default=None, help="comma-separated case ids (default: all)")
    ap.add_argument("--json", action="store_true", help="print the full results as JSON, for check_breaks.py")
    args = ap.parse_args()
    cases = read_cases()
    if args.ids:
        wanted = set(args.ids.split(","))
        cases = [c for c in cases if c["id"] in wanted]
    estimate = 0.0006 * args.k * len(cases)
    if spent() + estimate > BUDGET:
        sys.exit(f"about ${estimate:.2f} more would pass the ${BUDGET:.2f} budget (spent ${spent():.2f})")
    results = run_all(cases, args.k, args.workers)
    cost = sum(r["cost"] for r in results)
    add_spent(cost)
    if args.json:
        print(json.dumps(results))
    else:
        for r in results:
            print(("pass " if r["passed"] else "fail ") + r["id"])
    print(f"cost ${cost:.3f}; spent ${spent():.2f} of ${BUDGET:.2f}", file=sys.stderr)
    for r in results:
        for e in r["errors"][:1]:
            print(f"error in {r['id']}: {e}", file=sys.stderr)


if __name__ == "__main__":
    main()
