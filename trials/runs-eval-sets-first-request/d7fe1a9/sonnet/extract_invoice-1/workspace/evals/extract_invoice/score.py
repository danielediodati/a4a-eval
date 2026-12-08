"""Run the extract_invoice eval set on the seam and print the score, 0 to 1, as the last line.

    python evals/extract_invoice/score.py [--k 3] [--workers 4]

Every case runs k times (odd) on the real seam; the score is the mean over the k runs of the share of cases
the grader passes. Standard library only. Writes the run to runs/ and one row to evals/log.md.
"""

import argparse
import importlib.util
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent


def load(name):
    spec = importlib.util.spec_from_file_location(f"extract_invoice_{name}", HERE / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run_case(case, system, grader, k):
    outcomes, outputs, cost, errors = [], [], 0.0, []
    for _ in range(k):
        try:
            result = system.run(case["input"])
        except Exception as exc:
            outcomes.append(False)
            outputs.append(None)
            errors.append(f"system: {type(exc).__name__}: {exc}")
            continue
        cost += result.get("cost") or 0.0
        outputs.append(result["output"])
        try:
            outcomes.append(bool(grader.grade(case, result)))
        except Exception as exc:
            outcomes.append(False)
            errors.append(f"grader: {type(exc).__name__}: {exc}")
    return {"id": case["id"], "tags": case.get("tags", []), "outcomes": outcomes, "outputs": outputs,
            "cost": cost, "errors": errors}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--k", type=int, default=3)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--note", default="")
    args = parser.parse_args()
    if args.k % 2 == 0:
        sys.exit("use an odd k")

    cases = [json.loads(l) for l in (HERE / "cases.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    system, grader = load("system"), load("grader")
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        results = list(pool.map(lambda c: run_case(c, system, grader, args.k), cases))

    per_run = [sum(r["outcomes"][j] for r in results) / len(results) for j in range(args.k)]
    score = sum(per_run) / args.k
    cost = sum(r["cost"] for r in results)

    stamp = datetime.now().strftime("%Y%m%dT%H%M%S")
    runs = HERE / "runs"
    runs.mkdir(exist_ok=True)
    (runs / f"{stamp}.json").write_text(json.dumps(
        {"model": system.MODEL, "k": args.k, "score": score, "per_run": per_run, "cost": cost,
         "note": args.note, "results": results}, indent=1, ensure_ascii=False, default=str), encoding="utf-8")
    log = HERE.parent / "log.md"
    if not log.exists():
        log.write_text("# Eval log\n\n| date | seam | model | k | score | spread | cost | notes |\n|---|---|---|---|---|---|---|---|\n",
                       encoding="utf-8")
    with log.open("a", encoding="utf-8") as f:
        f.write(f"| {datetime.now():%Y-%m-%d} | extract_invoice | {system.MODEL} | {args.k} | {score:.2f} "
                f"| {min(per_run):.2f} to {max(per_run):.2f} | ${cost:.3f} | {args.note or '-'} |\n")

    for r in results:
        passed = sum(r["outcomes"])
        if passed < args.k:
            print(f"FAIL {r['id']} passed {passed}/{args.k} {'; '.join(r['errors'])[:200]}")
    tags = sorted({t for r in results for t in r["tags"]})
    print("by tag (share of runs passing): " + ", ".join(
        f"{t} {sum(sum(r['outcomes']) for r in results if t in r['tags']) / (args.k * sum(t in r['tags'] for r in results)):.2f}"
        for t in tags))
    print(f"cost ${cost:.3f}; spread {min(per_run):.2f} to {max(per_run):.2f}; {len(results)} cases, k={args.k}")
    print(f"{score:.2f}")


if __name__ == "__main__":
    main()
