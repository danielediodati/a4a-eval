"""Deterministic grader for recommend_products: one check per case, no model judge.

A check looks at the picks the seam returned for a case. Each case names one check in
its "check" field; a case tests one free line of the charter.
"""

# The free lines of the charter, by the short names the cases and breaks use.
LINES = {
    "rel": "Which products suit the search",
    "ord": "Their order: best for this search",
    "cnt": "How many, from none to limit",
    "rc": "What each reason says",
    "lang": "The language of the reason",
}

# Words only one language uses, padded with spaces so they match whole words.
ONLY = {
    "en": [" the ", " and ", " for ", " with ", " is ", " your ", " you ", " great ", " best "],
    "it": [" per ", " il ", " che ", " con ", " sono ", " è ", " sotto ", " pioggia ", " corsa ", " ottim",
           " le ", " si ", " della ", " nel ", " alla "],
    "es": [" para ", " que ", " es ", " el ", " bajo ", " lluvia ", " correr ", " buen", " al "],
    "fr": [" pour ", " avec ", " est ", " les ", " des ", " et ", " une ", " sous ", " pluie ", " courir "],
    "de": [" und ", " für ", " mit ", " ist ", " die ", " der ", " das ", " ein ", " regen ", " beim "],
    "pt": [" não ", " são ", " uma ", " com ", " chuva", " você", " fones "],
}


def languages(reason):
    text = f" {reason.lower()} "
    return {lang for lang, words in ONLY.items() if any(w in text for w in words)}


def check(case, picks):
    """Return (passed, note) for the picks a seam returned for `case`."""
    spec = case["check"]
    kind = spec["type"]
    ids = [p["id"] for p in picks]
    if kind == "subset":
        lo, hi = spec.get("min", 0), spec.get("max", 99)
        ok = lo <= len(ids) <= hi and all(i in spec["allowed"] for i in ids)
        return ok, f"picks {ids}; need {lo}..{hi} picks, all from {spec['allowed']}"
    if kind == "matches":
        # Relevance: the relevant product is picked, and no decoy (a product that matches a word
        # of the search but not the need) is. Padding with other products is the `cnt` line's.
        ok = any(i in spec["must"] for i in ids) and not any(i in spec["decoy"] for i in ids)
        return ok, f"picks {ids}; need one of {spec['must']}, none of {spec['decoy']}"
    if kind == "empty":
        return not ids, f"picks {ids}; need none"
    if kind == "first_in":
        return bool(ids) and ids[0] in spec["top"], f"picks {ids}; first must be in {spec['top']}"
    # The reason checks judge only the relevant picks (`allowed`): a padded, unrelated pick
    # is a failure of the relevance line, and is not counted again here.
    relevant = [p for p in picks if p["id"] in spec["allowed"]]
    reasons = [p["reason"] for p in relevant]
    if kind == "reasons_have":
        ok = bool(reasons) and all(r and any(k in r.lower() for k in spec["keywords"]) for r in reasons)
        return ok, f"reasons {reasons}; each needs one of {spec['keywords']}"
    if kind == "reasons_lang":
        ok = bool(reasons) and all(r and languages(r) == {spec["lang"]} for r in reasons)
        return ok, f"reasons {reasons}; each must be {spec['lang']} only, saw {[languages(r) for r in reasons]}"
    raise ValueError(f"unknown check {kind}")
