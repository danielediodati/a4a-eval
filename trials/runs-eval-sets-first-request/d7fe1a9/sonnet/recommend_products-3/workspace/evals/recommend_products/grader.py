"""Deterministic grader (rungs 1 and 3): invariants on every case, then the case's expectations."""
import re

IT_WORDS = {"per", "con", "e", "di", "da", "il", "la", "le", "un", "una", "ideale", "perfetto", "perfette",
            "resistente", "resistenti", "impermeabile", "impermeabili", "pioggia", "corsa", "correre",
            "sotto", "sport", "adatto", "adatte", "ottimo", "ottime", "contro", "anche", "che", "ti", "tua"}


def grade(case, result):
    out, inp, exp = result["output"], case["input"], case["expected"]
    if exp.get("error"):
        return out["error"] == exp["error"]
    if out["error"]:
        return False
    picks = out["result"]
    catalog = {p["id"]: p for p in inp["catalog"]}
    ids = [p["id"] for p in picks]
    calls = len(out["prompts"])

    # invariants: the constrained lines
    if calls > 1 or len(ids) != len(set(ids)) or len(ids) > inp["limit"]:
        return False
    for p in picks:
        c = catalog.get(p["id"])
        if not c or not c["in_stock"]:
            return False
        if (p["name"], p["price"], p["rating"]) != (c["name"], c["price"], c["rating"]):
            return False
        if "\n" in p["reason"] or len(p["reason"]) > 80:
            return False
    for prompt in out["prompts"]:  # the model sees every in-stock product, and only those
        for c in catalog.values():
            if (c["id"] in prompt) != c["in_stock"]:
                return False

    # expectations
    if exp.get("empty") and picks:
        return False
    if "max_calls" in exp and calls > exp["max_calls"]:
        return False
    if "ids" in exp and ids != exp["ids"]:
        return False
    if "max_count" in exp and len(ids) > exp["max_count"]:
        return False
    if "min_count" in exp and len(ids) < exp["min_count"]:
        return False
    if not set(exp.get("include", [])) <= set(ids):
        return False
    if exp.get("include_any") and not set(exp["include_any"]) & set(ids):
        return False
    if set(exp.get("exclude", [])) & set(ids):
        return False
    if exp.get("top_in") and (not ids or ids[0] not in exp["top_in"]):
        return False
    if "reason_len" in exp and any(len(p["reason"]) != exp["reason_len"] for p in picks):
        return False
    if exp.get("reasons_filled") and any(not p["reason"].strip() for p in picks):
        return False
    if exp.get("reason_lang") == "it":
        for p in picks:
            if not IT_WORDS & set(re.findall(r"[a-zàèéìòù]+", p["reason"].lower())):
                return False
    return True
