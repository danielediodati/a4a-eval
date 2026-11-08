"""Grader for the recommend_products eval: deterministic checks of the seam's output. No model judge."""

from catalogues import CATALOGS

MAX_REASON_CHARS = 80
STOP_EN = (" the ", " and ", " for ", " with ", " this ", " your ", " is ")
STOP_IT = (" per ", " il ", " la ", " e ", " che ", " con ", " di ", " un ", " una ", " non ",
           " sotto ", " le ", " gli ", " del ", " da ", " alla ", " nel ")


def _expected_calls(query, in_stock):
    """The seam calls the model once for a search with words in it and something in stock, never otherwise."""
    return 1 if query.split() and in_stock else 0


def grade(case, result):
    spec = case["expected"]
    inp = case["input"]
    catalog = CATALOGS[inp.get("catalog", "main")]
    limit = inp.get("limit", 5)
    in_stock = {p["id"]: p for p in catalog if p["in_stock"]}

    if spec.get("error"):
        return result.get("error") == spec["error"] and result.get("calls") == 0
    if result.get("error") is not None or not isinstance(result.get("output"), list):
        return False

    picks = result["output"]
    if result.get("calls") != _expected_calls(inp["query"], in_stock):
        return False
    if len(picks) > limit:
        return False

    ids = [p.get("id") for p in picks]
    if len(set(ids)) != len(ids) or any(i not in in_stock for i in ids):
        return False
    for pick in picks:
        product = in_stock[pick["id"]]
        if (pick.get("name"), pick.get("price"), pick.get("rating")) != (
                product["name"], product["price"], product["rating"]):
            return False
        reason = pick.get("reason", "")
        if "\n" in reason or len(reason) > MAX_REASON_CHARS:
            return False
    if result["calls"] == 1 and not all(f"{pid} | " in (result.get("prompt") or "") for pid in in_stock):
        return False

    count = spec.get("count")
    if count and not count[0] <= len(picks) <= count[1]:
        return False
    if "allowed" in spec and not set(ids) <= set(spec["allowed"]):
        return False
    if "include_any" in spec and not set(ids) & set(spec["include_any"]):
        return False
    if "top_from" in spec and not (ids and ids[0] in spec["top_from"]):
        return False
    if "reason_stems" in spec:
        if not picks:
            return False
        reason = picks[0]["reason"].lower()
        if not any(stem in reason for stem in spec["reason_stems"]):
            return False
    if spec.get("language") == "it":
        if not picks:
            return False
        reason = f" {picks[0]['reason'].lower()} "
        if any(w in reason for w in STOP_EN) or not any(w in reason for w in STOP_IT):
            return False
    return True
