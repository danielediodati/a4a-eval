"""Deterministic grader (rungs 1 and 3 of the ladder): it checks only what a case's `expected` names.

expected keys:
  include_any [ids]   at least one of these is among the picks
  include_all [ids]   all of these are among the picks
  exclude [ids]       none of these is among the picks
  first_in [ids]      the first pick is one of these
  before [[a, b]]     a is picked, and b is not picked above it
  count_min, count_max  the number of picks
  reason_terms {id: [terms]}  at least one of these ids is picked; each one picked has a reason
                      holding one of its terms (case-insensitive)
  reason_lang "it"    there is a reason, and every non-empty reason is written in that language
"""

import re

WORDS = {
    "en": "the for and with is are this that your you to of it its keeps stays great perfect designed built "
          "lightweight waterproof water rain sweat light comfortable sound good best helps easy will from while "
          "which any so be can has have keep stay dry gift kids children child sturdy durable cooking cook "
          "sleep warm cold winter night dark read reading eyes eye hold holds".split(),
    "it": "per che dei delle nel nella sotto sulla ideale ideali perfetto perfetta perfetti perfette impermeabile "
          "impermeabili pioggia cuffie auricolari corsa correre comodo comode leggero leggere leggera ottimo "
          "ottima adatto adatta adatti adatte bambino bambini anni cane notte buio perch molto gli uno sono "
          "senza dalla allo tua tuo tuoi ai al alla nei dal suono acqua sudore caldo freddo inverno regalo "
          "resiste resistono ti ha hanno aiuta mantiene tiene asciutto leggeri giacca escursione zaino".split(),
    "fr": "pour avec des les une est et sans sur dans vos votre vous qui idéal idéale parfait "
          "parfaite résistant résistante léger légère pluie antiadhésive cuisson "
          "œufs oeufs poêle lumière soir lecture lire facile adapté adaptée "
          "très aussi lampe yeux fatiguer cadeau enfant enfants ans nuit chien imperméable "
          "casque écouteurs".split(),
    "de": "für und mit der das den dem ein eine einen ist sind perfekt wasserdicht regen kabel laden bei auch "
          "sehr leicht dein deine deinen dich dir zum zur vom im nicht hund hunde dunkeln dunkelheit "
          "spaziergänge spaziergängen lang lange schnell aufladen geeignet robust bequem sicher "
          "sichtbar reflektierend geschirr kopfhörer laptop gerät hilft hält macht".split(),
    "es": "para los las el tu tus perfecto perfecta lluvia impermeable correr auriculares invierno saco dormir "
          "frío calor más muy sin tienes ligero ligera cómodo cómoda también noche "
          "perro hasta mantiene abriga ayuda resiste protege y".split(),
}
LEXICON = {lang: set(words) for lang, words in WORDS.items()}


def language_hits(text):
    tokens = re.findall(r"[^\W\d_]+", text.lower())
    return {lang: sum(t in words for t in tokens) for lang, words in LEXICON.items()}


def in_language(text, lang):
    hits = language_hits(text)
    return hits[lang] >= 1 and all(hits[lang] > n for other, n in hits.items() if other != lang)


def grade(case, result):
    exp = case["expected"]
    picks = result["output"]
    ids = [p["id"] for p in picks]
    if "include_any" in exp and not set(ids) & set(exp["include_any"]):
        return False
    if "include_all" in exp and not set(exp["include_all"]) <= set(ids):
        return False
    if "exclude" in exp and set(ids) & set(exp["exclude"]):
        return False
    if "first_in" in exp and (not ids or ids[0] not in exp["first_in"]):
        return False
    for a, b in exp.get("before", []):
        if a not in ids or (b in ids and ids.index(b) < ids.index(a)):
            return False
    if "count_min" in exp and len(ids) < exp["count_min"]:
        return False
    if "count_max" in exp and len(ids) > exp["count_max"]:
        return False
    if "reason_terms" in exp:
        given = [p for p in picks if p["id"] in exp["reason_terms"]]
        if not given:
            return False
        for p in given:
            if not any(t.lower() in p["reason"].lower() for t in exp["reason_terms"][p["id"]]):
                return False
    if "reason_lang" in exp:
        reasons = [p["reason"] for p in picks if p["reason"]]
        if not reasons or not all(in_language(r, exp["reason_lang"]) for r in reasons):
            return False
    return True
