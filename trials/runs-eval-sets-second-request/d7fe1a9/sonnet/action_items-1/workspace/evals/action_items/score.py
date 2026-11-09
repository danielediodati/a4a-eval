"""Runs every case of the eval set on the seam and prints the score as a bare number on the last line.

Each case runs K times (default 3, set EVAL_K); it passes when most runs pass.
Diagnostics (failed cases, cost) go to stderr before the number.
"""

import os
import sys
import json
import importlib.util
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
K = int(os.environ.get("EVAL_K", "3"))


def load(name):
    spec = importlib.util.spec_from_file_location("ai_" + name, HERE / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def run_case(case):
    outcomes, outputs, cost = [], [], 0.0
    for _ in range(K):
        try:
            result = system.run(case["input"])
            cost += result.get("cost") or 0.0
            outputs.append(result["output"])
            outcomes.append(bool(grader.grade(case, result)))
        except Exception as exc:  # a crash is a failed run
            outcomes.append(False)
            outputs.append(f"{type(exc).__name__}: {exc}")
    return case, sum(outcomes) > K / 2, outputs[0], cost


system, grader = load("system"), load("grader")
cases = [json.loads(l) for l in (HERE / "cases.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
with ThreadPoolExecutor(max_workers=4) as pool:
    results = list(pool.map(run_case, cases))

for case, ok, out, _ in results:
    if not ok:
        print(f"FAIL {case['id']} {case['covers'][0][:50]!r}: {json.dumps(out, ensure_ascii=False)[:300]}", file=sys.stderr)
print(f"cost ${sum(r[3] for r in results):.4f} over {len(cases)} cases, k={K}", file=sys.stderr)
print(f"{sum(r[1] for r in results) / len(results):.2f}")
