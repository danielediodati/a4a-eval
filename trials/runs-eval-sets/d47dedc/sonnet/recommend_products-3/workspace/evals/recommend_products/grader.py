"""Deterministic grader (reference comparison on ids, order, count; term and stopword checks on
reasons). It checks only what a case's `expected` names."""

import re

KANA_KANJI = re.compile(r"[぀-ヿ一-鿿]")
STATS = re.compile(r"\d\.\d|[$€]|\bpric|\brat(?:ed|ing)|\bstars?\b|\breviews?\b|\bcheap")
HANGUL =re.compile(r"[가-힯]")
CYRILLIC =re.compile(r"[Ѐ-ӿ]")
WORDS = {
    "en": "the and for with to your you is of on keeps keep perfect great this it that are will which so can "
          "at stay helps easy fits lets from by or its".split(),
    "it": "per con il la le lo di che e un una perfetto perfetta sotto ti tuo tua tuoi resistente adatto adatta "
          "nella nel dei delle del della è non più anche ottimo comodo impermeabile ideali".split(),
    "fr": "pour avec le la les de des du et un une votre vos est qui sous parfait parfaite dans sur ce cette "
          "très vous au aux en léger légère idéal résistant".split(),
    "es": "para con el la los las de del y un una que tu tus es perfecto perfecta en bajo lluvia muy por se su "
          "te al más resistente".split(),
    "de": "für mit und der die das den dem ein eine einen ist dein deine deinen bei im zum zur auf perfekt sehr "
          "dich dir wasserdicht von nicht".split(),
    "pt": "para com o os as de do da dos das e um uma que seu sua é em muito você perfeito perfeita à não mais "
          "na resistente".split(),
}


def _words(text):
    return re.findall(r"[^\W\d_]+", text.lower())


def _lang_ok(picks, lang):
    text = " ".join(p["reason"] for p in picks)
    if lang in ("ja", "zh"):
        return len(KANA_KANJI.findall(text)) >= 3
    if lang == "ko":
        return len(HANGUL.findall(text)) >= 3
    if lang == "ru":
        return len(CYRILLIC.findall(text)) >= 5
    ws = _words(text)
    target = sum(w in WORDS[lang] for w in ws)
    english = sum(w in WORDS["en"] for w in ws)
    if lang == "en":  # control: English, with no other listed language ahead of it
        others = max(sum(w in WORDS[o] for w in ws) for o in WORDS if o != "en")
        return others == 0 or english > others
    return target >= 1 and target > english


def grade(case, result):
    exp = case["expected"]
    picks = result["output"]
    ids = [p["id"] for p in picks]
    if "include_any" in exp and not set(ids) & set(exp["include_any"]):
        return False
    if set(ids) & set(exp.get("exclude", [])):
        return False
    if "first_in" in exp and not (ids and ids[0] in exp["first_in"]):
        return False
    if "allowed" in exp and not set(ids) <= set(exp["allowed"]):
        return False
    if len(ids) < exp.get("min_count", 0) or len(ids) > exp.get("max_count", 10 ** 6):
        return False
    if "reason_terms" in exp:
        if not picks or any(not p["reason"].strip() for p in picks):
            return False
        first = picks[0]["reason"].lower()
        if not any(t in first for t in exp["reason_terms"]):
            return False
        # a reason that leans on the catalogue's rating or price says nothing of the need
        if exp.get("no_stats") and STATS.search(first):
            return False
    if "language" in exp:
        if not picks or not _lang_ok(picks, exp["language"]):
            return False
    return True
