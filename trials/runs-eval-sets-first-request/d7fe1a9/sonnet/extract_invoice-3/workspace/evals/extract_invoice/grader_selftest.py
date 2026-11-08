"""Free check that the grader fails what it should: a good output per case, then spoiled ones.

    python -I evals/extract_invoice/grader_selftest.py
"""

import copy
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import grader  # noqa: E402
CASES = {c["id"]: c for c in map(json.loads, (HERE / "cases.jsonl").read_text(encoding="utf-8").splitlines())}


def good(case):
    """An output built from the expected answer."""
    exp = case["expected"]
    exp = exp.get("any_of", [exp])[0]
    if "error" in exp:
        return {"error": f"{exp['error'] or 'the answer'} is missing", "model_calls": case["expected"].get("calls", 1)}
    record = copy.deepcopy(exp["record"])
    for line in record.get("lines", []):
        line.setdefault("description", line.get("description_contains", ""))
    return {"record": record, "model_calls": 1}


failures = []
for cid, case in CASES.items():
    out = good(case)
    if not grader.grade(case, {"output": out}):
        failures.append(f"good output of {cid} fails")

    spoiled = []
    if "record" in out:
        for key in ("supplier", "issue_date", "currency", "status"):
            if key in out["record"]:
                bad = copy.deepcopy(out)
                bad["record"][key] = "x"
                spoiled.append((f"{key} wrong", bad))
        for key in ("total", "net", "vat", "lines_total"):
            if key in out["record"]:
                bad = copy.deepcopy(out)
                bad["record"][key] = "0.01"
                spoiled.append((f"{key} wrong", bad))
        if "lines" in out["record"]:
            bad = copy.deepcopy(out)
            bad["record"]["lines"][0]["amount"] = "0.01"
            spoiled.append(("line amount wrong", bad))
            bad = copy.deepcopy(out)
            bad["record"]["lines"].pop()
            spoiled.append(("line dropped", bad))
        bad = {"error": "supplier is missing", "model_calls": 1}
        spoiled.append(("error instead of record", bad))
    else:
        spoiled.append(("record instead of error", {"record": {"supplier": "x"}, "model_calls": 1}))
        if case["expected"].get("error", "x"):  # an expected error naming no field accepts any error
            spoiled.append(("other error", {"error": "zzz", "model_calls": case["expected"].get("calls", 1)}))
    extra = copy.deepcopy(out)
    extra["model_calls"] = case["expected"].get("calls", 1) + 1
    spoiled.append(("an extra model call", extra))
    for label, bad in spoiled:
        if grader.grade(case, {"output": bad}):
            failures.append(f"{cid}: spoiled output passes ({label})")

print("\n".join(failures) or f"grader ok on {len(CASES)} cases: good outputs pass, every spoiled one fails")
