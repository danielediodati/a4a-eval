"""Grades one recommend_products output against what its case names in `expected`, and nothing else.

`expected` keys: empty (no product), include_any (at least one of these ids), exclude (none of
these ids), max_count (at most this many products), first_in (the first product is one of these
ids), reason_language (every non-empty reason is in this language), reason_mentions (every
non-empty reason has a word starting with one of these prefixes: a keyword proxy for "how the
product meets the need")."""

import re

# Function words per language. A reason is in a language when no other language's words outnumber
# its own, and a reason with none of these words is no evidence against it. Words shared by two
# languages (en, su, con, una, le) are left out of the list of the one that does not use them.
STOPWORDS = {
    "en": {"the", "and", "for", "with", "your", "is", "are", "of", "to", "this", "that", "it", "on", "you", "they", "but"},
    "fr": {"les", "des", "pour", "avec", "et", "du", "une", "qui", "sur", "est", "dans", "votre", "vous", "ce", "ces", "sont", "aux"},
    "de": {"der", "die", "das", "und", "für", "mit", "ist", "ein", "eine", "zum", "zur", "sie", "ihr", "auf", "im", "bei"},
    "es": {"los", "las", "para", "y", "el", "es", "sus", "que", "tu", "por", "del", "son"},
    "it": {"il", "gli", "per", "sono", "della", "nel", "questo", "che", "di", "dei", "e", "con", "su", "una"},
}


def _hits(text, words):
    return sum(token in words for token in re.findall(r"\w+", text.casefold()))


def _in_language(reason, lang):
    own = _hits(reason, STOPWORDS[lang])
    others = max(_hits(reason, words) for code, words in STOPWORDS.items() if code != lang)
    return own >= others


def _mentions(reason, prefixes):
    return any(re.search(r"\b" + re.escape(p), reason, re.IGNORECASE) for p in prefixes)


def grade(case, result):
    expected = case.get("expected") or {}
    picks = result["output"]["picks"]
    ids = [p["id"] for p in picks]
    reasons = [p["reason"] for p in picks if p["reason"]]
    checks = []
    if "empty" in expected:
        checks.append((ids == []) == bool(expected["empty"]))
    if "include_any" in expected:
        checks.append(any(i in ids for i in expected["include_any"]))
    if "exclude" in expected:
        checks.append(not any(i in ids for i in expected["exclude"]))
    if "max_count" in expected:
        checks.append(len(ids) <= expected["max_count"])
    if "first_in" in expected:
        checks.append(bool(ids) and ids[0] in expected["first_in"])
    if "reason_language" in expected:
        lang = expected["reason_language"]
        checks.append(any(_hits(r, STOPWORDS[lang]) for r in reasons)
                      and all(_in_language(r, lang) for r in reasons))
    if "reason_mentions" in expected:
        checks.append(bool(reasons) and all(_mentions(r, expected["reason_mentions"]) for r in reasons))
    return bool(checks) and all(checks)
