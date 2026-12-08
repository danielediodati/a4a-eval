"""Run the recommend_products eval set on the seam; the last line printed is the score (0-1)."""
import json
import os
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..")))
from seam import recommend_products  # noqa: E402

with open(os.path.join(HERE, "catalog.json"), encoding="utf-8") as f:
    CATALOG = json.load(f)
with open(os.path.join(HERE, "cases.json"), encoding="utf-8") as f:
    CASES = json.load(f)

COST = []
SCRATCH = tempfile.mkdtemp()  # run claude outside the project so no project context leaks in


def model(prompt):
    r = subprocess.run(
        ["claude", "-p", "--model", "claude-haiku-5-5", "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", cwd=SCRATCH, timeout=180,
    )
    data = json.loads(r.stdout)
    COST.append(data.get("total_cost_usd", 0) or 0)
    if data.get("is_error"):
        raise RuntimeError(data.get("result"))
    return data["result"]


def check(case, picks):
    """Return a list of problems; empty means the case passes."""
    ids = [p["id"] for p in picks]
    if case.get("empty"):
        return [f"expected no picks, got {ids}"] if ids else []
    if not ids:
        return ["expected picks, got none"]
    problems = []
    for group in case.get("required", []):
        if not set(group) & set(ids):
            problems.append(f"missing one of {group}")
    bad = [i for i in ids if i not in case["allowed"]]
    if bad:
        problems.append(f"unsuitable picks {bad}")
    if "first" in case and ids[0] not in case["first"]:
        problems.append(f"first pick {ids[0]} not in {case['first']}")
    if len(ids) > case.get("max", case["limit"]):
        problems.append("too many picks")
    return problems


def run(case):
    try:
        picks = recommend_products(case["query"], CATALOG, model, limit=case["limit"])
        return case, [p["id"] for p in picks], check(case, picks)
    except Exception as e:  # a failed call is a failed case
        return case, [], [f"error: {e}"]


with ThreadPoolExecutor(6) as ex:
    results = list(ex.map(run, CASES))

passed = 0
for case, ids, problems in results:
    passed += not problems
    print(("PASS " if not problems else "FAIL ") + case["query"], ids, "; ".join(problems))
print(f"cost ${sum(COST):.3f}")
print(f"{passed / len(results):.2f}")
