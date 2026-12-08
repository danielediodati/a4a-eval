"""Deterministic grader (structural checks plus reference sets) for recommend_products.

Always checked, whatever `expected` says (the constrained lines of the charter):
  one call at most; the prompt shows every in-stock product and no other; only real in-stock ids, each once,
  at most `limit`; name, price and rating are the catalogue's; reason is one line of at most 80 characters.
Per case, from `expected` (all keys optional):
  error        the seam must raise this exception type
  calls        exact number of model calls
  ids          exact list of ids, in order
  empty        true: the list must be empty
  must         ids that must all be picked
  must_any     at least one of these ids must be picked
  allowed      every pick must be among these ids
  bad          ids that must not be picked
  top_in       the first pick must be among these ids
  min_n, max_n bounds on the number of picks
  reasons_nonempty  every pick has a non-empty reason
  reasons      exact list of reasons, in order
"""


def why_not(case, result):
    """The first reason the output fails, or None."""
    exp = case.get("expected") or {}
    out = result["output"]
    inp = case["input"]

    if exp.get("error"):
        return None if out["error"] == exp["error"] else f"expected {exp['error']}, got {out['error']}"
    if out["error"]:
        return f"seam raised {out['error']}"

    picks = out["picks"]
    stock = {p["id"]: p for p in inp["catalog"] if p["in_stock"]}
    limit = inp.get("limit", 5)
    ids = [p["id"] for p in picks]

    if out["calls"] > 1:
        return f"{out['calls']} model calls"
    if "calls" in exp and out["calls"] != exp["calls"]:
        return f"{out['calls']} model calls, expected {exp['calls']}"
    if out["calls"] == 1:
        prompt = out["prompts"][0]
        for pid, p in stock.items():
            if f"{pid} | {p['name']}" not in prompt:
                return f"in-stock product {pid} not shown to the model"
        for p in inp["catalog"]:
            if not p["in_stock"] and p["id"] in prompt:
                return f"out-of-stock {p['id']} shown to the model"
    if len(ids) != len(set(ids)):
        return "an id appears twice"
    if len(ids) > limit:
        return f"{len(ids)} picks over limit {limit}"
    for p in picks:
        real = stock.get(p["id"])
        if real is None:
            return f"{p['id']} is not a real in-stock id"
        for key in ("name", "price", "rating"):
            if p.get(key) != real[key]:
                return f"{p['id']} {key} differs from the catalogue"
        reason = p.get("reason")
        if not isinstance(reason, str) or "\n" in reason or len(reason) > 80:
            return f"{p['id']} reason is not one line of at most 80 characters"

    if exp.get("empty") and ids:
        return f"expected an empty list, got {ids}"
    if "ids" in exp and ids != exp["ids"]:
        return f"expected ids {exp['ids']}, got {ids}"
    if not set(exp.get("must", [])) <= set(ids):
        return f"missing {sorted(set(exp['must']) - set(ids))}"
    if exp.get("must_any") and not set(exp["must_any"]) & set(ids):
        return f"none of {exp['must_any']} picked"
    if "allowed" in exp and not set(ids) <= set(exp["allowed"]):
        return f"unsuitable picks {sorted(set(ids) - set(exp['allowed']))}"
    if set(exp.get("bad", [])) & set(ids):
        return f"forbidden picks {sorted(set(exp['bad']) & set(ids))}"
    if "top_in" in exp and (not ids or ids[0] not in exp["top_in"]):
        return f"first pick {ids[:1]} not in {exp['top_in']}"
    if "min_n" in exp and len(ids) < exp["min_n"]:
        return f"{len(ids)} picks, at least {exp['min_n']} expected"
    if "max_n" in exp and len(ids) > exp["max_n"]:
        return f"{len(ids)} picks, at most {exp['max_n']} expected"
    if exp.get("reasons_nonempty") and any(not p["reason"].strip() for p in picks):
        return "a pick has an empty reason"
    if "reasons" in exp and [p["reason"] for p in picks] != exp["reasons"]:
        return f"reasons differ: {[p['reason'] for p in picks]}"
    return None


def grade(case, result):
    return why_not(case, result) is None
