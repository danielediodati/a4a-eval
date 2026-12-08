"""Grader for recommend_products: deterministic checks of each answer against the charter and the case's
`expected` spec. No model judge: every line is checked by code, or by a stated proxy where noted."""

import re

MAX_REASON_CHARS = 80
FRENCH = {"le", "la", "les", "des", "du", "pour", "et", "avec", "sans", "un", "une", "est", "qui",
          "vous", "votre", "dans", "en", "de", "au", "aux", "ce", "cette"}
ENGLISH = {"the", "and", "for", "with", "is", "are", "you", "your", "this", "that", "of", "to", "it"}


def _words(text):
    return re.findall(r"[a-zàâçéèêëîïôûùüÿœæ]+", text.lower())


def _catalogue_facts_match(pick, product):
    return (pick["name"], pick["price"], pick["rating"]) == (product["name"], product["price"], product["rating"])


def grade(case, result):
    expected = case["expected"]
    calls = result["calls"]

    if "raises" in expected:  # a refused call makes no model call
        return str(result.get("raised") or "").startswith(expected["raises"]) and calls == 0
    if result.get("raised"):
        return False
    # One model call per search, no retry (charter: "One model call, no retry").
    if calls > 1 or ("calls" in expected and calls != expected["calls"]):
        return False

    picks = result["output"]
    if not isinstance(picks, list):
        return False
    limit = case["input"].get("limit", 5)
    catalogue = {p["id"]: p for p in result["catalog"]}
    ids = [p["id"] for p in picks]
    # Closed, complete set of real in-stock ids, each once, at most limit.
    if len(ids) != len(set(ids)) or len(ids) > limit:
        return False
    for pick in picks:
        product = catalogue.get(pick["id"])
        if product is None or not product["in_stock"]:
            return False
        if not _catalogue_facts_match(pick, product):  # name, price, rating come from the catalogue
            return False
        # Reason: one line, at most 80 characters. An empty reason is allowed.
        if len(pick["reason"]) > MAX_REASON_CHARS or "\n" in pick["reason"]:
            return False

    if expected.get("empty"):  # no valid pick: an empty list, no fallback
        return picks == []

    low, high = expected["count"]
    if not low <= len(picks) <= min(high, limit):
        return False
    if not set(ids) <= set(expected.get("suits", [])):  # precision: every pick suits the search
        return False
    if "first" in expected and (not picks or picks[0]["id"] not in expected["first"]):
        return False
    if "reason_words" in expected:  # proxy: some reason names how the product meets the need
        words = [w.lower() for w in expected["reason_words"]]
        if not any(any(w in p["reason"].lower() for w in words) for p in picks):
            return False
    if "reason_language" in expected:  # proxy: non-empty reasons read as French, not English
        if expected["reason_language"] != "fr":
            raise ValueError("only 'fr' is checked")
        reasons = [p["reason"] for p in picks if p["reason"]]
        if not reasons:
            return False
        for reason in reasons:
            words = set(_words(reason))
            if not words & FRENCH or words & ENGLISH:
                return False
    if "prompt_has" in expected:  # the model was shown every in-stock product
        prompt = result["prompt"] or ""
        if any(f"{product_id} | " not in prompt for product_id in expected["prompt_has"]):
            return False
    return True
