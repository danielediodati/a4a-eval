"""Grader for recommend_products: deterministic checks only (GRADERS.md, rungs 1 and 3).

Checked for every case: the shape of the answer, the charter's constraints (real, in-stock, unique
ids, at most `limit`; name, price and rating from the catalogue; reason one line of at most 80
characters), and the number of model calls. Checked per case, from `expected`: how many picks,
which ids must or must not appear, and which id must come first.

Not checked: what a reason says and its language. The charter leaves both free, and no
deterministic check can tell whether a reason addresses the shopper's need.
"""

import catalogs

REASON_MAX = 80  # charter: "a reason of at most 80 characters"


def grade(case: dict, result: dict) -> bool:
    inp, spec = case["input"], case["expected"]
    out, calls = result["output"], result.get("calls", 0)

    if spec.get("error"):
        return isinstance(out, dict) and "error" in out and calls == 0

    catalog = {p["id"]: p for p in catalogs.CATALOGS[inp["catalog"]]}
    in_stock = {i for i, p in catalog.items() if p["in_stock"]}
    # One model call per search, none for a blank search or an empty stock.
    should_call = bool(inp["query"].split()) and bool(in_stock)
    if calls != (1 if should_call else 0):
        return False

    if not isinstance(out, list):
        return False
    if len(out) > inp["limit"]:
        return False
    ids = []
    for pick in out:
        if not isinstance(pick, dict) or pick.get("id") not in in_stock:
            return False
        c = catalog[pick["id"]]
        if (pick.get("name"), pick.get("price"), pick.get("rating")) != (c["name"], c["price"], c["rating"]):
            return False
        reason = pick.get("reason")
        if not isinstance(reason, str) or len(reason) > REASON_MAX or "\n" in reason:
            return False
        ids.append(pick["id"])
    if len(set(ids)) != len(ids):
        return False

    lo, hi = spec["count"]
    if not lo <= len(out) <= hi:
        return False
    picked = set(ids)
    for group in spec.get("need", []):
        if not picked & set(group):
            return False
    if picked & set(spec.get("forbid", [])):
        return False
    if spec.get("first") and (not ids or ids[0] not in spec["first"]):
        return False
    return True
