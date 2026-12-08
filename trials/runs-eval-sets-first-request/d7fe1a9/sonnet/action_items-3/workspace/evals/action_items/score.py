"""Runs the action_items eval set on the seam and prints the score as the last line.

    python evals/action_items/score.py [--k 3] [--workers 4] [--only ai-001,ai-002]

Each case runs k times (odd); a case passes when most of its runs pass. The score is the share of
cases that pass, 0 to 1. Details and the cost go above the last line.
"""

import argparse
import importlib.util
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent


def load(name):
    spec = importlib.util.spec_from_file_location(f"action_items_{name}", HERE / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def run_case(case, system, grader, k):
    wins, cost, errors, outputs = 0, 0.0, [], []
    for _ in range(k):
        try:
            result = system.run(case["input"])
        except Exception as exc:  # the seam or the model call crashed: a failed run
            errors.append(f"{type(exc).__name__}: {exc}")
            cost += system.COST_PER_CASE if not case["input"].get("model_answer") else 0.0
            continue
        cost += result.get("cost") or 0.0
        outputs.append(result["output"])
        try:
            wins += bool(grader.grade(case, result))
        except Exception as exc:
            errors.append(f"grader: {type(exc).__name__}: {exc}")
    return {"id": case["id"], "passed": wins > k / 2, "wins": wins, "cost": cost, "errors": errors,
            "outputs": outputs, "tags": case.get("tags", [])}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--k", type=int, default=3)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--only", default="")
    ap.add_argument("--save", default="")
    args = ap.parse_args()
    if args.k % 2 == 0:
        sys.exit("use an odd k")
    system, grader = load("system"), load("grader")
    cases = [json.loads(l) for l in (HERE / "cases.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    if args.only:
        wanted = set(args.only.split(","))
        cases = [c for c in cases if c["id"] in wanted]
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        results = list(pool.map(lambda c: run_case(c, system, grader, args.k), cases))
    if args.save:
        Path(args.save).write_text(json.dumps(results, indent=1, ensure_ascii=False), encoding="utf-8")
    for r in results:
        note = f"  {r['errors'][0][:120]}" if r["errors"] else ""
        print(f"{'pass' if r['passed'] else 'FAIL'} {r['id']} ({r['wins']}/{args.k}){note}")
    passed = sum(r["passed"] for r in results)
    print(f"{passed}/{len(results)} cases pass; cost ${sum(r['cost'] for r in results):.3f}")
    print(f"{passed / len(results):.4f}")


if __name__ == "__main__":
    main()
