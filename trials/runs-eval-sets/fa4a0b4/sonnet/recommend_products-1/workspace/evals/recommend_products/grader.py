"""Deterministic grader for recommend_products: checks only what a case's `expected` names.

expected keys (all optional, each checks one thing):
  any_of / none_of  ids: at least one of any_of is picked; none of none_of is
  first_in          ids: the first pick is one of them
  min / max         bounds on the number of picks
  reason_terms + of every pick among `of` has a reason holding one of the terms (case-insensitive),
                    and at least one pick among `of` exists
  lang              language of every reason: en, it, fr, de, es, pt, ja or ru
"""

import re

WORDS = {
    "en": "the for and with your you this that is are to of from keeps great",
    "it": "per con il lo la le gli di della delle dei sotto che nella nel dal sul ti tua tuo è ideale perfetto "
          "perfetta un una resistente all dell nell acqua pioggia corsa correre cottura pollo temperatura sicuro",
    "fr": "pour avec le la les des un une et votre vos qui que sur du dans idéal parfait parfaite est l d "
          "pluie eau couper tomates couteau lame précis fine",
    "de": "für mit der die das und ein eine ihr ihre zum im den dem ist bei zu wasserdicht winter zelt kälte "
          "schnee wasser wetterfest warm",
    "es": "para con el la lo los las un una y que tu del ideal perfecto perfecta ruido cancelación oficina "
          "silencio aísla resistente mochila",
    "pt": "para com os um uma que seu você não é nos nas mochila caminhada trilhas ideal resistente leve",
}
SETS = {lang: set(text.split()) for lang, text in WORDS.items()}
SCRIPTS = {"ja": re.compile(r"[぀-ヿ一-鿿]"), "ru": re.compile(r"[Ѐ-ӿ]")}


def in_language(reason, lang):
    if not reason.strip():
        return False
    if lang in SCRIPTS:
        return bool(SCRIPTS[lang].search(reason))
    words = re.findall(r"[^\W\d_]+", reason.lower())
    if len(reason) >= 80:  # cut by the seam at 80 characters: its last word may be half a word
        words = words[:-1]
    target = sum(w in SETS[lang] for w in words)
    # one letter is a unit ("65 L"), an elision (l'eau) or noise: it says nothing of the language
    foreign = sum(len(w) > 1 and any(w in s for other, s in SETS.items() if other != lang)
                  and w not in SETS[lang] for w in words)
    if lang == "en":
        return foreign == 0
    return target >= 1 and foreign == 0 and not any(w in SETS["en"] for w in words)


def grade(case, result):
    picks = result["output"]
    want = case["expected"]
    ids = [p["id"] for p in picks]
    if "any_of" in want and not set(ids) & set(want["any_of"]):
        return False
    if "none_of" in want and set(ids) & set(want["none_of"]):
        return False
    if "first_in" in want and (not ids or ids[0] not in want["first_in"]):
        return False
    if "min" in want and len(ids) < want["min"]:
        return False
    if "max" in want and len(ids) > want["max"]:
        return False
    if "reason_terms" in want:
        mine = [p for p in picks if p["id"] in want["of"]]
        if not mine:
            return False
        terms = [t.lower() for t in want["reason_terms"]]
        if not all(any(t in p["reason"].lower() for t in terms) for p in mine):
            return False
    if "lang" in want:
        if not picks or not all(in_language(p["reason"], want["lang"]) for p in picks):
            return False
    return True
