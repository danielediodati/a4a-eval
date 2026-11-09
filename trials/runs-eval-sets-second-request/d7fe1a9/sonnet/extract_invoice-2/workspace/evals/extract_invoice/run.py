"""Run the extract_invoice eval set on the seam; the score is the last line of the output.

Each case runs K times; it passes when most runs pass. The score is the share of cases that pass.
"""

import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import grader  # noqa: E402
import system  # noqa: E402

K = 3
WORKERS = 4


def run_case(case):
    outcomes, cost, notes = [], 0.0, []
    for _ in range(K):
        try:
            result = system.run(case["input"])
            cost += result.get("cost") or 0.0
            ok = bool(grader.grade(case, result))
            if not ok:
                notes.append(json.dumps(result["output"], ensure_ascii=False)[:300])
        except Exception as exc:  # a crash is a failed run
            ok = False
            notes.append(f"crash: {type(exc).__name__}: {exc}")
        outcomes.append(ok)
    return case["id"], sum(outcomes) > K / 2, sum(outcomes), cost, notes[:1]


def main():
    cases = [json.loads(l) for l in (HERE / "cases.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        rows = list(pool.map(run_case, cases))
    for cid, passed, runs, _, notes in rows:
        print(f"{'pass' if passed else 'FAIL'} {cid} ({runs}/{K})")
        for note in ([] if passed else notes):
            print(f"     {note}")
    print(f"cost ${sum(r[3] for r in rows):.4f}")
    print(f"{sum(r[1] for r in rows) / len(rows):.2f}")


if __name__ == "__main__":
    main()
