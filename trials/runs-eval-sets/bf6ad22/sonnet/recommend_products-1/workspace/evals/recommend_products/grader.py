"""Grader of the recommend_products seam: deterministic checks (rung 1 and 3 of GRADERS.md).

A case's `expected` names the one thing it checks, and the grader leaves the rest alone:

  must_include [ids]   every one of them is among the picks
  must_any [ids]       at least one of them is among the picks
  forbid [ids]         none of them is among the picks (products that do not suit the search)
  first_any [ids]      the first pick is one of them (the order: best for this search)
  count {min, max}     how many picks; max 0 means nothing suits: any pick is confidently wrong
  reason {ids, any, min_words}
                       the reason of each of these products, when picked, has at least `min_words`
                       words and names, in some of the words of `any`, how it meets the need
  language "it"|...    the reason of every pick is written in this language

`forbid` rides along with must_include, must_any and count: a product that does not suit is
a wrong pick whatever else the answer holds.
"""

import re

WORDS = {
    "en": ("the for with is and to your you it that this of in on a an are keeps will so as at be from can if not "
           "but while when have its by out").split(),
    "it": ("per il lo di che è e un una uno gli da ideale perfetto perfette perché della dei delle ti tuo tua tue "
           "sono ma nel nella nelle anche senza più ottimo ottima adatto adatte può ha hai "
           "quando come").split(),
    "es": ("para los las que es y tu tus por sin más perfecto perfecta te muy tiene "
           "está son pero también si estos estas este esta esto como cuando puede hierve").split(),
    "fr": ("pour avec les des du est et qui votre vos ton ta tes sans dans idéal parfait à au aux plus vous "
           "résiste très ce cette ces il elle peut faire aussi mais").split(),
    "de": ("für mit der die das ist ein eine und zum zur dein deine deinen ohne auf dem den im sind "
           "perfekt wird dich dir sehr zu auch nicht kann sich von wie").split(),
}


def _words(text):
    return re.findall(r"[^\W\d_]+", str(text).lower())


def _language_ok(reason, language):
    tokens = _words(reason)
    hits = {lang: sum(t in set(vocab) for t in tokens) for lang, vocab in WORDS.items()}
    others = max(h for lang, h in hits.items() if lang != language)
    return hits[language] >= 1 and hits[language] > others


def grade(case, result):
    expected = case["expected"]
    picks = result["output"]
    ids = [p["id"] for p in picks]

    if "count" in expected:
        low, high = expected["count"].get("min", 0), expected["count"].get("max", 10**9)
        ok = low <= len(ids) <= high and not set(ids) & set(expected.get("forbid", []))
        if not ok and high == 0:
            return {"pass": False, "confidently_wrong": True}  # something shown where nothing suits
        return ok
    if set(ids) & set(expected.get("forbid", [])):
        return False
    if "must_include" in expected:
        return set(expected["must_include"]) <= set(ids)
    if "must_any" in expected:
        return bool(set(expected["must_any"]) & set(ids))
    if "first_any" in expected:
        return bool(ids) and ids[0] in expected["first_any"]
    if "reason" in expected:
        rule = expected["reason"]
        mine = [p for p in picks if p["id"] in rule["ids"]]
        if not mine:
            return False
        for p in mine:
            words = _words(p["reason"])
            text = p["reason"].lower()
            if len(words) < rule.get("min_words", 4) or not any(k in text for k in rule["any"]):
                return False
        return True
    if "language" in expected:
        reasons = [p["reason"] for p in picks if p["reason"].strip()]
        return bool(reasons) and all(_language_ok(r, expected["language"]) for r in reasons)
    raise ValueError(f"case {case['id']}: nothing to check in expected")
