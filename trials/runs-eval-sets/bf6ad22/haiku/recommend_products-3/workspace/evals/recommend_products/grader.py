"""Grader for recommend_products. Each check is named in a case's `expected`; the rest of the output
is not looked at:

    pick_any          at least one of these ids is picked
    not_pick          none of these ids is picked
    first             the first pick is this id
    min_count         at least this many picks
    max_count         at most this many picks
    reason_language   every non-empty reason is in this language (it, es, fr or en)
"""

import re

OWN = {
    "it": {"il", "per", "con", "di", "che", "non", "una", "un", "questo", "questa", "sono", "del",
           "sotto", "ideale", "regalo", "cuoco", "alla", "della", "dei"},
    "es": {"para", "con", "de", "que", "los", "las", "bajo", "ideal", "muy", "sin", "es", "una",
           "regalo", "cocina", "del", "al"},
    "fr": {"pour", "avec", "des", "les", "une", "est", "qui", "sous", "du", "idéal", "cadeau", "le",
           "la", "et", "aux", "votre", "un"},
}
ENGLISH = {"the", "and", "for", "with", "of", "to", "is", "that", "this", "are", "your", "from"}
FOREIGN = set().union(*OWN.values())


def words(text):
    return set(re.findall(r"[^\W\d_]+", text.lower()))


def in_language(picks, language):
    reasons = [p["reason"] for p in picks if p["reason"]]
    if not reasons:
        return False
    for reason in reasons:
        w = words(reason)
        if language == "en":
            if w & FOREIGN:
                return False
        elif w & ENGLISH or not w & OWN[language]:
            return False
    return True


def grade(case, result):
    expected = case["expected"]
    picks = result["output"]
    ids = [p["id"] for p in picks]
    if "pick_any" in expected and not any(i in expected["pick_any"] for i in ids):
        return False
    if "not_pick" in expected and any(i in expected["not_pick"] for i in ids):
        return False
    if "first" in expected and (not ids or ids[0] != expected["first"]):
        return False
    if "min_count" in expected and len(ids) < expected["min_count"]:
        return False
    if "max_count" in expected and len(ids) > expected["max_count"]:
        return False
    if "reason_language" in expected and not in_language(picks, expected["reason_language"]):
        return False
    return True
