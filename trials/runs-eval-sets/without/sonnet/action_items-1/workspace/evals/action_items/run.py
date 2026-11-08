"""Run the action_items eval set on seam.py; the last line of output is the pass rate."""
import json
import os
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)
sys.path.insert(0, HERE)

from seam import extract_action_items  # noqa: E402
from cases import A, M, CASES  # noqa: E402

CLAUDE = shutil.which("claude") or "claude"
COST = [0.0]


def call_model(prompt):
    p = subprocess.run(
        [CLAUDE, "-p", "--model", "claude-haiku-5-5", "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180)
    if p.returncode != 0:
        raise RuntimeError(p.stderr.strip() or p.stdout.strip())
    data = json.loads(p.stdout)
    COST[0] += data.get("total_cost_usd") or 0
    return data["result"]


def grade(case, items, calls):
    errs = []
    if calls > case.get("calls", 1):
        errs.append(f"{calls} model calls")
    if "calls" in case and calls != case["calls"]:
        errs.append(f"expected {case['calls']} calls, got {calls}")
    if "n" in case and len(items) != case["n"]:
        errs.append(f"expected {case['n']} items, got {len(items)}")
    if "min" in case and len(items) < case["min"]:
        errs.append(f"expected >= {case['min']} items, got {len(items)}")
    if "max" in case and len(items) > case["max"]:
        errs.append(f"expected <= {case['max']} items, got {len(items)}")
    positions = []
    for e in case.get("items", []):
        hit = next((i for i, it in enumerate(items)
                    if any(k.lower() in it.task.lower() for k in e["kw"])), None)
        if hit is None:
            errs.append(f"missing item {e['kw']}")
            continue
        positions.append(hit)
        it = items[hit]
        o = e["owner"]
        if isinstance(o, str) and o.startswith("~"):
            if not it.owner or o[1:].lower() not in it.owner.lower():
                errs.append(f"{e['kw']}: owner {it.owner!r}, wanted contains {o[1:]!r}")
        elif it.owner != o:
            errs.append(f"{e['kw']}: owner {it.owner!r}, wanted {o!r}")
        want = date.fromisoformat(e["due"]) if e["due"] else None
        if it.due != want:
            errs.append(f"{e['kw']}: due {it.due}, wanted {want}")
    if case.get("ordered") and positions != sorted(positions):
        errs.append("items out of order")
    for f in case.get("forbid", []):
        if any(f.lower() in it.task.lower() for it in items):
            errs.append(f"forbidden {f!r} in tasks")
    if "max_task" in case and any(len(it.task) > case["max_task"] for it in items):
        errs.append("task too long")
    return errs


def run_case(case):
    n = [0]

    def model(prompt):
        n[0] += 1
        return call_model(prompt)

    meeting = date.fromisoformat(case.get("meeting", M))
    try:
        items = extract_action_items(case["notes"], A, meeting, model)
    except Exception as exc:  # a failed call is a failed case
        return case["id"], [f"error: {exc}"], []
    return case["id"], grade(case, items, n[0]), items


def main():
    with ThreadPoolExecutor(max_workers=6) as ex:
        results = list(ex.map(run_case, CASES))
    passed = 0
    for cid, errs, items in results:
        if errs:
            print(f"FAIL {cid}: " + "; ".join(errs))
            for it in items:
                print(f"       got: {it.task!r} | {it.owner} | {it.due}")
        else:
            passed += 1
            print(f"pass {cid}")
    print(f"cost ${COST[0]:.3f}")
    print(f"{passed / len(results):.2f}")


if __name__ == "__main__":
    main()
