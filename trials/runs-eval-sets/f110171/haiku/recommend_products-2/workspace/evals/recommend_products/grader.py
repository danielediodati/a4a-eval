"""Grades one recommend_products output against what its case's `expected` names, and nothing else.

Reference checks on the ids the seam returned: no model judge, so nothing here needs calibrating.
"""


def grade(case: dict, result: dict) -> bool:
    picks = result["output"]
    ids = [p["id"] for p in picks]
    expected = case["expected"]
    if "any_of" in expected and not any(i in expected["any_of"] for i in ids):
        return False
    if "none_of" in expected and any(i in expected["none_of"] for i in ids):
        return False
    if "first_in" in expected and not (ids and ids[0] in expected["first_in"]):
        return False
    if "count_min" in expected and len(ids) < expected["count_min"]:
        return False
    if "count_max" in expected and len(ids) > expected["count_max"]:
        return False
    return True
