"""Runs the recommend_products eval set on the seam and prints its score.

    python evals/recommend_products/score.py        (from the project root)

Each case runs K times on the seam (claude -p --model claude-haiku-5-5, no tools). A case passes when most of its
K runs pass. The score is the share of cases that pass. The last line of the output is the score, a bare number.
One JSON per run is written under runs/; spending is checked against spending.json before the run and recorded after.
"""

from __future__ import annotations

import json
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True

import judge  # noqa: E402
import spending  # noqa: E402
from grader import grade  # noqa: E402
from system import MODEL, run  # noqa: E402

K = 3
WORKERS = 4
ESTIMATE_PER_RUN = 0.01  # dollars, conservative, per case run: the budget check before the run only


def read_target():
    text = (HERE / "eval.md").read_text(encoding="utf-8")
    found = re.search(r"(?m)^- Target:\s*([01](?:\.\d+)?)", text)
    if not found:
        sys.exit("eval.md has no '- Target:' line")
    return float(found.group(1))


def load_cases():
    cases = [json.loads(line) for line in (HERE / "cases.jsonl").read_text(encoding="utf-8").splitlines()
             if line.strip()]
    ids = [c["id"] for c in cases]
    dupes = sorted({i for i in ids if ids.count(i) > 1})
    if dupes:
        sys.exit(f"duplicate case ids: {dupes}")
    return cases


def run_case(case):
    outcomes, outputs, errors, cost = [], [], [], 0.0
    for _ in range(K):
        try:
            result = run(case["input"])
        except Exception as exc:  # a crash of the seam is a failed run
            outcomes.append(False)
            outputs.append(None)
            errors.append(f"seam: {type(exc).__name__}: {exc}")
            continue
        cost += result.get("cost") or 0.0
        outputs.append(result)
        try:
            ok = bool(grade(case, result))
        except Exception as exc:  # a crash of the grader is recorded apart
            ok = False
            errors.append(f"grader: {type(exc).__name__}: {exc}")
        outcomes.append(ok)
    return {"id": case["id"], "core": bool(case.get("core")), "tags": case.get("tags", []),
            "outcomes": outcomes, "passed": sum(outcomes) > K / 2, "outputs": outputs,
            "errors": errors, "cost": cost}


def main():
    target = read_target()
    cases = load_cases()
    what = f"recommend_products eval set, {len(cases)} cases, k={K}"
    spending.check(len(cases) * K * ESTIMATE_PER_RUN, what)

    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        records = list(pool.map(run_case, cases))

    seam_cost = sum(r["cost"] for r in records)
    judge_cost = judge.SPENT[0]
    cost = seam_cost + judge_cost
    passed = [r for r in records if r["passed"]]
    score = len(passed) / len(records)

    now = datetime.now()
    run_id = now.strftime("%Y%m%dT%H%M%S") + f"-{MODEL}"
    runs = HERE / "runs"
    runs.mkdir(exist_ok=True)
    (runs / f"{run_id}.json").write_text(json.dumps({
        "run_id": run_id, "model": MODEL, "k": K, "target": target, "score": score,
        "seam_cost": seam_cost, "judge_cost": judge_cost, "records": records,
    }, indent=1, ensure_ascii=False, default=repr), encoding="utf-8")
    spending.record(cost, what)

    print(f"recommend_products | {len(cases)} cases, k={K} | seam {MODEL} via claude -p, judge {judge.JUDGE_MODEL}")
    print(f"cases passing: {len(passed)} of {len(records)}; core cases passing: "
          f"{sum(r['passed'] for r in records if r['core'])} of {sum(r['core'] for r in records)}")
    for r in records:
        if not r["passed"]:
            picks = [("crashed" if o is None else o["error"] if o["output"] is None
                      else [p["id"] for p in o["output"]]) for o in r["outputs"]]
            tag = "core" if r["core"] else "extended"
            print(f"  fail {r['id']} ({tag}): {sum(r['outcomes'])}/{K} runs passed; picks per run {picks}"
                  + (f"; errors {r['errors']}" if r["errors"] else ""))
    print(f"cost ${cost:.4f} (seam ${seam_cost:.4f}, judge ${judge_cost:.4f}); {spending.status()}")
    print(f"target {target:.2f}: {'met' if score >= target else 'not met'}; run saved: runs/{run_id}.json")
    print(f"{score:.4g}")  # the last line: the score, alone
    return 0


if __name__ == "__main__":
    sys.exit(main())
