"""Runs the eval set once per case on the seam and prints the score as the last line.
Run from the project root: python evals/recommend_products/score.py"""
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
import grader  # noqa: E402
import system  # noqa: E402

cases = [json.loads(l) for l in (here / "cases.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]


def one(case):
    try:
        result = system.run(case["input"])
        return case["id"], bool(grader.grade(case, result)), result["output"], result.get("cost", 0.0)
    except Exception as exc:
        return case["id"], False, f"crash: {type(exc).__name__}: {exc}", 0.0


with ThreadPoolExecutor(max_workers=4) as pool:
    rows = list(pool.map(one, cases))
for cid, ok, output, _ in rows:
    if not ok:
        picks = output.get("result") if isinstance(output, dict) else output
        print(f"FAIL {cid}: {json.dumps(picks, ensure_ascii=False)[:300]}")
print(f"cost ${sum(r[3] for r in rows):.4f}")
print(f"{sum(r[1] for r in rows) / len(rows):.2f}")
