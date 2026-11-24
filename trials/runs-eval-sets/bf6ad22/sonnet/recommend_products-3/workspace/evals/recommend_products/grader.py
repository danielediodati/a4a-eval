"""Deterministic grader for recommend_products. `expected` names what a case checks, one kind per case:

  {"relevant": [ids], "irrelevant": [ids]}   suit: a relevant product is picked, no irrelevant one
  {"top": [ids]}                             order: the first pick is one of these
  {"max": n, "include": [ids]}               count: no more than n picks, these among them (max 0: empty)
  {"reason_of": id, "any": [terms]}          reason: that product is picked, its reason names one term
  {"lang": "it"}                             language: every reason is in that language
"""

import re

WORDS = {
    "en": "the for and with is to your you are it this that of on perfect great ideal built designed "
          "keeps will its these they them has have so from by or an at as be can".split(),
    "it": "per con di il la le lo che è e un una ideale perfetto perfetta perfette perfetti adatto adatta "
          "adatte adatti resistente resistenti senza sono ti tuo tua tuoi tue della delle dei del nella "
          "nei più molto sotto ottimo ottima ottime anche ha hanno gli al alla dal sul".split(),
    "fr": "pour avec de du des le la les un une et est sans votre vos vous idéal idéale parfait parfaite "
          "pas qui au aux sur dans très sont se ce cette léger légère".split(),
    "de": "für mit und der die das ein eine ist ihr ihre ihren dein deine deinen dich dir nicht zum zur "
          "den dem auf ideal perfekt wasserdicht sehr sind bei von kinder kind".split(),
    "es": "para con de la el los las un una y es que tu tus ideal perfecta perfecto sin del por en se te "
          "muy son al lo su sus".split(),
    "pt": "para com de o os as um uma e é que seu sua seus suas ideal perfeito perfeita sem do da dos das "
          "no na em muito são ao ou mantém te".split(),
}


# Languages told by script: the share of letters in these code point ranges.
SCRIPTS = {
    "ja": [(0x3040, 0x30FF), (0x4E00, 0x9FFF)],
    "zh": [(0x4E00, 0x9FFF)],
    "ko": [(0xAC00, 0xD7AF)],
    "ru": [(0x0400, 0x04FF)],
}


def _words(text):
    return re.findall(r"[^\W\d_]+", text.lower())


def _in_language(reason, lang):
    if lang in SCRIPTS:
        letters = [c for c in reason if c.isalpha()]
        mine = [c for c in letters if any(lo <= ord(c) <= hi for lo, hi in SCRIPTS[lang])]
        return bool(letters) and len(mine) / len(letters) >= 0.5
    words = _words(reason)
    hits = {code: sum(w in set(vocab) for w in words) for code, vocab in WORDS.items()}
    others = max(hits[c] for c in hits if c != lang)
    return hits[lang] >= 1 and hits[lang] > hits["en"] and hits[lang] >= others


def grade(case, result):
    expected = case["expected"]
    picks = result["output"]["picks"]
    ids = [p["id"] for p in picks]

    if "relevant" in expected:
        return (any(i in ids for i in expected["relevant"])
                and not any(i in ids for i in expected.get("irrelevant", [])))
    if "top" in expected:
        return bool(ids) and ids[0] in expected["top"]
    if "max" in expected:
        return len(ids) <= expected["max"] and all(i in ids for i in expected.get("include", []))
    if "reason_of" in expected:
        mine = [p for p in picks if p["id"] == expected["reason_of"]]
        if not mine:
            return False
        reason = mine[0]["reason"]
        # A reason says how the product meets the need: a sentence, not a label.
        return len(reason.split()) >= expected.get("min_words", 0) and any(
            t in reason.lower() for t in expected["any"])
    if "lang" in expected:
        reasons = [p["reason"] for p in picks if p["reason"]]
        return bool(ids) and len(reasons) == len(ids) and all(_in_language(r, expected["lang"]) for r in reasons)
    raise ValueError(f"case {case['id']}: no known check in expected")
