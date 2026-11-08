"""Grader for recommend_products. Deterministic only: the charter's constraints are checked by code, and each
case's hand-written expectation (which products fit, how many, which comes first) by reference. No model judge."""

MAX_REASON = 80


def grade(case: dict, result: dict) -> bool:
    inp = case["input"]
    exp = case.get("expected") or {}
    query = " ".join(str(inp.get("query", "")).split())
    limit = inp["limit"]
    catalog = {p["id"]: p for p in inp["catalog"]}
    in_stock = {i for i, p in catalog.items() if p["in_stock"]}
    out = result.get("output")
    calls = result.get("calls")

    if "raises" in exp:
        return out == {"raised": exp["raises"]} and calls == 0
    if not isinstance(out, list) or not isinstance(calls, int):
        return False

    # Every case: one model call per search, none for a blank search or nothing in stock.
    expect_call = bool(query) and bool(in_stock)
    checks = [calls == (1 if expect_call else 0), len(out) <= limit]
    ids = [p.get("id") for p in out if isinstance(p, dict)]
    checks.append(len(ids) == len(out))
    checks.append(len(set(ids)) == len(ids))  # each once
    checks.append(all(i in in_stock for i in ids))  # real, in stock
    for p in out:
        cat = catalog.get(p.get("id")) if isinstance(p, dict) else None
        checks.append(cat is not None and p.get("name") == cat["name"]
                      and p.get("price") == cat["price"] and p.get("rating") == cat["rating"])
        reason = p.get("reason") if isinstance(p, dict) else None
        checks.append(isinstance(reason, str) and len(reason) <= MAX_REASON and "\n" not in reason)
    if not expect_call:
        checks.append(out == [])
    if expect_call:
        # The model was shown every in-stock product, and no out-of-stock one.
        prompt = (result.get("prompts") or [""])[0]
        checks.append(all(f"{i} | " in prompt for i in in_stock))
        checks.append(all(f"{i} | " not in prompt for i in catalog if i not in in_stock))

    # Per case: the hand-written expectation.
    picked = set(ids)
    if "count" in exp:
        lo, hi = exp["count"]
        checks.append(lo <= len(out) <= hi)
    if "must_pick_one_of" in exp:
        checks.append(bool(picked & set(exp["must_pick_one_of"])))
    if "must_not_pick" in exp:
        checks.append(not (picked & set(exp["must_not_pick"])))
    if "top_one_of" in exp:
        checks.append(bool(ids) and ids[0] in exp["top_one_of"])
    return all(checks)
