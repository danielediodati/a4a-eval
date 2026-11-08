"""Runs the whole eval set on the seam and prints the score, a bare number from 0 to 1, as the last line.

    python evals/triage_ticket/score.py          (from the project directory)

Each case runs K times; a case passes when most runs pass. Failures are listed before the score.
"""
import importlib.util
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
K = 3
WORKERS = 6


def load(name):
    spec = importlib.util.spec_from_file_location("tt_" + name, HERE / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


system, grader = load("system"), load("grader")
cases = [json.loads(l) for l in (HERE / "cases.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]


def run_case(case):
    wins, cost, last = 0, 0.0, None
    for _ in range(K):
        try:
            res = system.run(case["input"])
            cost += res.get("cost") or 0.0
            last = res["output"]
            wins += bool(grader.grade(case, res))
        except Exception as exc:  # a crash is a failed run
            last = f"{type(exc).__name__}: {exc}"
    return case["id"], wins > K / 2, wins, cost, last


with ThreadPoolExecutor(max_workers=WORKERS) as pool:
    rows = list(pool.map(run_case, cases))

for cid, ok, wins, _, last in rows:
    if not ok:
        res = last.get("result") if isinstance(last, dict) else last
        print(f"FAIL {cid} ({wins}/{K}): {json.dumps(res, ensure_ascii=False)[:200]}", file=sys.stderr)
print(f"cost ${sum(r[3] for r in rows):.4f}", file=sys.stderr)
print(f"{sum(r[1] for r in rows) / len(rows):.2f}")
