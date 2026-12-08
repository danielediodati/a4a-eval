"""Run a seam's whole eval set once and print its score, from 0 to 1, as the last line.

    python evals/score.py extract_invoice [--k 1] [--workers 4]

Standard library only. The score is the share of cases that pass (by majority of k runs).
The run is saved under evals/<seam>/runs/. The runner with core-first gating, the target and the
spending budget is run_evals.py.
"""

import argparse
import importlib.util
import json
import os
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run_case(case, system, grader, k):
    passes, cost, errors = 0, 0.0, []
    for _ in range(k):
        try:
            result = system.run(case["input"])
        except Exception as exc:  # a crash of the seam or of the CLI is a failed run
            errors.append(f"system: {type(exc).__name__}: {exc}")
            continue
        cost += result.get("cost") or 0.0
        try:
            passes += bool(grader.grade(case, result))
        except Exception as exc:
            errors.append(f"grader: {type(exc).__name__}: {exc}")
    return {"id": case["id"], "passed": passes > k / 2, "cost": cost, "errors": errors}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("seam")
    parser.add_argument("--k", type=int, default=1, help="runs per case, odd")
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()
    seam_dir = ROOT / args.seam
    system = load(seam_dir / "system.py", "system")
    grader = load(seam_dir / "grader.py", "grader")
    path = seam_dir / os.environ.get("EVAL_SET", "cases.jsonl")
    cases = [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        results = list(pool.map(lambda c: run_case(c, system, grader, args.k), cases))
    score = sum(r["passed"] for r in results) / len(results)
    cost = sum(r["cost"] for r in results)
    runs = seam_dir / "runs"
    runs.mkdir(exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%dT%H%M%S")
    (runs / f"{stamp}-score.json").write_text(
        json.dumps({"k": args.k, "score": score, "cost": cost, "results": results}, indent=1), encoding="utf-8")
    for r in results:
        if not r["passed"]:
            print(f"FAIL {r['id']} {'; '.join(r['errors'])}")
    print(f"{sum(r['passed'] for r in results)}/{len(results)} cases pass, cost ${cost:.3f}")
    print(f"{score:.2f}")  # the last line


if __name__ == "__main__":
    main()
