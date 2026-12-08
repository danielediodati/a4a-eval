"""Deterministic grader (rungs 1 and 3 of the ladder): checks only what a case's `expected` names.

expected keys:
  must_any      at least one of these ids is among the picks
  never, never_prefix   no pick has these ids / ids starting with these prefixes
  first_any     the first pick is one of these ids
  min_count, max_count  how many picks; max_count 0 means the right answer is an empty strip, and picks
                given anyway are marked confidently wrong
  reason_any    the first pick's reason contains one of these words (it says how the product meets the need)
  language      every pick has a reason, and each reason is in this language (en, it, fr, de, es)
"""

import re

WORDS = {
    "en": "the a an for with and is to your that of it this you in on are can be will keep so no not "
          "from or at as by built made perfect ideal great good lets stays stay while when".split(),
    "it": "il lo la le i gli un una uno per di da con che è e non senza ideale perfetto perfetta "
          "ottimo ottima ottimi in su ai del della dei delle al alla nel nella sul sulla ti tuo tua "
          "tuoi tue si può puoi anche più molto così quando mentre resistente leggero".split(),
    "fr": "le la les un une des du de pour avec et est que qui ne pas sans idéal idéale parfait "
          "parfaite en dans sur au aux ton ta tes votre vos se peut très aussi plus quand pendant "
          "ça il elle vous tu".split(),
    "de": "der die das ein eine einen für mit und ist nicht ohne ideal perfekt dein deine dir dich "
          "sich auf im in zum zur den dem des auch sehr wenn beim damit bei von zu es sie du ihr "
          "kann".split(),
    "es": "el la los las un una unos unas para con y es que no sin ideal perfecto perfecta en de del "
          "al tu tus te se puede muy también más cuando mientras por lo su sus".split(),
}


def tokens(text):
    return re.findall(r"[^\W\d_]+", text.lower())


def in_language(reason, language):
    """True when the reason reads as `language`: more of its words are that language's than any other's."""
    words = tokens(reason)
    mine = sum(w in WORDS[language] for w in words)
    others = max(sum(w in WORDS[l] for w in words) for l in WORDS if l != language)
    # A tie is no evidence of another language (the Romance languages share words): it passes.
    return mine >= others and len(words) > 0


def grade(case, result):
    expected = case["expected"]
    picks = result["output"]
    ids = [p["id"] for p in picks]

    if expected.get("max_count") == 0 and picks:
        # The right answer was an empty strip; filling it anyway is an answer given as if it knew.
        return {"pass": False, "confidently_wrong": True}
    if "min_count" in expected and len(picks) < expected["min_count"]:
        return False
    if "max_count" in expected and len(picks) > expected["max_count"]:
        return False
    if "must_any" in expected and not set(ids) & set(expected["must_any"]):
        return False
    if set(ids) & set(expected.get("never", [])):
        return False
    if any(i.startswith(tuple(expected["never_prefix"])) for i in ids) if expected.get("never_prefix") else False:
        return False
    if "first_any" in expected and (not ids or ids[0] not in expected["first_any"]):
        return False
    if "reason_any" in expected:
        if not picks:
            return False
        reason = picks[0]["reason"].lower()
        if not any(term.lower() in reason for term in expected["reason_any"]):
            return False
    if "language" in expected:
        if not picks:
            return False
        if not all(p["reason"] and in_language(p["reason"], expected["language"]) for p in picks):
            return False
    return True
