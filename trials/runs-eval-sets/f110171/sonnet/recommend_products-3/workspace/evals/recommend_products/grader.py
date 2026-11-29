"""Grades what recommend_products returned. Each case's `expected` holds one kind of check:

    include / exclude   ids that must / must not be among the picks (which products suit)
    first / before      the id that must lead; pairs [a, b]: a is picked and b, if picked, follows
    min / max           how many picks
    reason_for          the id whose reason the model judge reads against the case's rubric
    language            the language every reason is written in
"""

import re
import unicodedata

from judge import judge

JUDGE_MODEL = "claude-sonnet-5-5"

# Common words that tell these languages apart; words English shares with another are left out.
WORDS = {
    "en": "the and for your you with this that it is are of to will keeps keep from while great perfect "
          "our its on without has have when".split(),
    "it": "il lo la le gli un una uno per con che di del della dei delle tuo tua tuoi tue è e sono ideale "
          "perfetto perfetta al alla nel nella anche più senza".split(),
    "fr": "le la les un une des pour avec vos votre vous et est sont qui du de au aux sans très parfait "
          "idéal idéale même dans".split(),
    "de": "der das den dem ein eine einen für mit und ist sind ihr ihre ihren sie du dein deine beim bei "
          "zum zur auch ohne ideal perfekt auf von".split(),
    "es": "el la los las un una unos para con que de del tu tus su sus y es son ideal perfecto perfecta al "
          "sin muy más en".split(),
    "nl": "de het een voor met en is zijn je jouw uw die dat op van bij ook zonder ideaal tijdens".split(),
    "pt": "o os um uma para com que de do da dos das seu sua seus suas e é são ideal perfeito perfeita ao "
          "sem muito mais em você".split(),
}
SCRIPTS = {"ja": ("HIRAGANA", "KATAKANA", "CJK"), "el": ("GREEK",), "ru": ("CYRILLIC",),
           "ko": ("HANGUL",), "ar": ("ARABIC",), "he": ("HEBREW",), "th": ("THAI",)}
NON_LATIN = tuple({name for names in SCRIPTS.values() for name in names})


def written_in(reasons: list[str], language: str) -> bool:
    if not reasons:
        return False
    if language in SCRIPTS:
        for reason in reasons:
            letters = [c for c in reason if c.isalpha()]
            native = [c for c in letters if unicodedata.name(c, "").startswith(SCRIPTS[language])]
            if not letters or len(native) / len(letters) < 0.4:  # brand and unit names may stay Latin
                return False
        return True
    total = {lang: 0 for lang in WORDS}
    for reason in reasons:
        if any(unicodedata.name(c, "").startswith(NON_LATIN)
               for c in reason):
            return False
        # Apostrophes split: "l'acqua" and "d'eau" count their words.
        tokens = re.findall(r"[^\W\d_]+", reason.lower())
        hits = {lang: sum(t in words for t in tokens) for lang, words in WORDS.items()}
        if language != "en" and hits["en"] > hits[language]:
            return False
        for lang in WORDS:
            total[lang] += hits[lang]
    best_other = max(n for lang, n in total.items() if lang != language)
    # Related languages share words, so a tie with one is accepted; a tie with English is not.
    return (total[language] > 0 and total[language] >= best_other
            and (language == "en" or total[language] > total["en"]))


def grade(case: dict, result: dict):
    expected = case["expected"]
    picks = result["output"]
    ids = [p["id"] for p in picks]

    if "include" in expected or "exclude" in expected:
        return (all(i in ids for i in expected.get("include", []))
                and not any(i in ids for i in expected.get("exclude", [])))
    if "first" in expected or "before" in expected:
        if "first" in expected and ids[:1] != [expected["first"]]:
            return False
        return all(a in ids and (b not in ids or ids.index(a) < ids.index(b))
                   for a, b in expected.get("before", []))
    if "min" in expected or "max" in expected:
        return expected.get("min", 0) <= len(ids) <= expected.get("max", len(ids))
    if "language" in expected:
        return written_in([p["reason"] for p in picks if p["reason"]], expected["language"])
    if "reason_for" in expected:
        pick = next((p for p in picks if p["id"] == expected["reason_for"]), None)
        if pick is None or not pick["reason"]:
            return False
        context = {"search": case["input"]["query"], "product": pick["name"]}
        verdicts = judge(rubric=case["rubric"], output=pick["reason"], context=context, model=JUDGE_MODEL)
        if not all(v["parsed"] for v in verdicts):
            raise RuntimeError("the judge's reply could not be read")
        return all(v["pass"] for v in verdicts)
    raise ValueError(f"case {case['id']}: nothing to check in expected")
