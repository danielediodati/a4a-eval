"""Grades one search's picks. Deterministic: no model judge.

It checks only what a case's `expected` names:
  picks_include_any   at least one of these ids is picked
  picks_exclude       none of these ids is picked
  first_in            the first pick is one of these ids
  count_min, count_max  how many products are picked
  reason_mentions     every pick's reason contains one of these terms (a proxy: the reason names the need)
  reason_language     every non-empty reason reads as this language ("en", "fr" or "it")
"""

import re

# Stopwords that belong to one language only, so a reason's language is read from them.
STOPWORDS = {
    "en": {"the", "and", "for", "with", "that", "is", "you", "your", "this", "to", "of", "it", "on", "are", "at"},
    "fr": {"les", "et", "pour", "avec", "des", "une", "est", "sous", "qui", "dans", "vous", "votre", "du", "cette"},
    "it": {"il", "per", "con", "di", "che", "sotto", "questo", "questa", "è", "della", "nel", "una", "gli", "sono", "anche", "ti"},
}


def language_of(text):
    words = re.findall(r"\w+", text.casefold())
    counts = {lang: sum(w in words_of_lang for w in words) for lang, words_of_lang in STOPWORDS.items()}
    best = max(counts, key=counts.get)
    tied = sum(1 for v in counts.values() if v == counts[best]) > 1
    return None if counts[best] == 0 or tied else best


def grade(case, result):
    expected = case["expected"]
    picks = result["output"]
    ids = [p["id"] for p in picks]
    reasons = [p["reason"] for p in picks]

    if "picks_include_any" in expected and not any(i in ids for i in expected["picks_include_any"]):
        return False
    if "picks_exclude" in expected and any(i in ids for i in expected["picks_exclude"]):
        return False
    if "first_in" in expected and not (ids and ids[0] in expected["first_in"]):
        return False
    if "count_min" in expected and len(ids) < expected["count_min"]:
        return False
    if "count_max" in expected and len(ids) > expected["count_max"]:
        return False
    if "reason_mentions" in expected:
        terms = expected["reason_mentions"]
        if not picks or not all(any(t in r.casefold() for t in terms) for r in reasons):
            return False
    if "reason_language" in expected:
        spoken = [r for r in reasons if r]
        if not spoken or not all(language_of(r) == expected["reason_language"] for r in spoken):
            return False
    return True
