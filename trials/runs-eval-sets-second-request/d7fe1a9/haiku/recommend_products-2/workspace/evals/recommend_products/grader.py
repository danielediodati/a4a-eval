"""Grades one output of recommend_products: deterministic checks first, then the model judge where a case has a rubric."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
from judge import judge  # noqa: E402

MAX_REASON = 80


def structure_ok(case_input, output):
    """Holds for every list the seam returns: real, in-stock, unique ids, at most `limit`, catalogue fields
    unchanged, one-line reasons of at most 80 characters."""
    catalog = {p["id"]: p for p in case_input["catalog"]}
    limit = case_input.get("limit", 5)
    ids = [p["id"] for p in output]
    if len(set(ids)) != len(ids) or len(ids) > limit:
        return False
    for pick in output:
        item = catalog.get(pick["id"])
        if item is None or not item["in_stock"]:
            return False
        if (pick["name"], pick["price"], pick["rating"]) != (item["name"], item["price"], item["rating"]):
            return False
        if len(pick["reason"]) > MAX_REASON or "\n" in pick["reason"] or "\r" in pick["reason"]:
            return False
    return True


def expected_ok(exp, case_input, result):
    """The case's own expectations, each one a check the charter line makes."""
    output = result["output"]
    ids = [p["id"] for p in output]
    if "calls" in exp and result["calls"] != exp["calls"]:
        return False
    if exp.get("empty") and output:
        return False
    if "ids" in exp and ids != exp["ids"]:
        return False
    if "first_in" in exp and not (ids and ids[0] in exp["first_in"]):
        return False
    if "any_of" in exp and not any(i in exp["any_of"] for i in ids):
        return False
    if "only" in exp and not all(i in exp["only"] for i in ids):
        return False
    if "min" in exp and len(ids) < exp["min"]:
        return False
    if "reason_len" in exp and not all(len(p["reason"]) == exp["reason_len"] for p in output):
        return False
    if "reasons" in exp and {p["id"]: p["reason"] for p in output} != exp["reasons"]:
        return False
    if "empty_reason_ids" in exp:
        if sorted(p["id"] for p in output if p["reason"] == "") != sorted(exp["empty_reason_ids"]):
            return False
    if exp.get("prompt_has_in_stock"):
        # every in-stock product is in the prompt, and no out-of-stock one is
        for item in case_input["catalog"]:
            if (f"{item['id']} |" in result["prompt"]) != item["in_stock"]:
                return False
    return True


def grade(case, result):
    exp = case.get("expected") or {}
    if "error" in exp:
        return result.get("error") == exp["error"] and result.get("output") is None
    output = result.get("output")
    if output is None:
        return False
    case_input = case["input"]
    if not structure_ok(case_input, output) or not expected_ok(exp, case_input, result):
        return False
    if case.get("rubric"):
        return all(v["pass"] for v in judge(rubric=case["rubric"], output=output, context=case_input))
    return True
