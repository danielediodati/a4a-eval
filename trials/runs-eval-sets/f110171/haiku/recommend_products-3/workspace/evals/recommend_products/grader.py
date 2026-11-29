"""Grader for recommend_products. Checks only what a case's `expected` names; the reasons are not graded."""


def grade(case: dict, result: dict) -> bool:
    expected = case.get("expected") or {}
    ids = [p["id"] for p in result["output"]]
    if not all(isinstance(p, dict) and "id" in p for p in result["output"]):
        return False
    if "must_include" in expected and not set(expected["must_include"]) <= set(ids):
        return False
    if "must_exclude" in expected and set(expected["must_exclude"]) & set(ids):
        return False
    if "top" in expected and (not ids or ids[0] != expected["top"]):
        return False
    if "max_count" in expected and len(ids) > expected["max_count"]:
        return False
    return True
