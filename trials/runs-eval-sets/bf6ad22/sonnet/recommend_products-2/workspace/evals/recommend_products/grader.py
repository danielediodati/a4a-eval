"""Deterministic grader for recommend_products (structural checks on the picks).

A case's `expected` names what it checks, and nothing else is looked at:

  include        ids that must all be among the picks
  include_any    at least one of these ids must be among the picks
  exclude        ids that must not be among the picks
  first_in       the first pick is one of these ids
  count_min / count_max   the number of picks
  empty          true: the right answer is no pick at all; a strip of unrelated products
                 is an answer given as if the search had matches: confidently wrong
  reason_terms   {id: [terms]}: that product is picked and its reason says at least one term
  reason_groups  {id: [[need words], [feature words]]}: that product is picked and its reason says at
                 least one word of each group
  language       "en" | "it" | "fr" | "de" | "es" | "pt": every reason is in that language,
                 and there is at least one pick
"""

import re

MARKERS = {
    "en": """the for with and is are your you to of in on this that it its so keeps ideal perfect great best
        designed built stays comfortable waterproof rain running run sweat kids kid child cable charge sound
        noise listen music wear easy long light lightweight fits any from while can will has have all day
        keep it's stay get gets track tracks safe sturdy quality value cheap price""",
    "it": """per con che il lo gli dei delle della nelle nel sul sulla ai alla alle è e un una uno ideale perfetto
        perfetta ottimo ottima adatto adatta comodo comoda resistente impermeabile pioggia corsa correre tuo
        tua tuoi tue ti ricarica cavo bambini bambino bambina musica suono lungo lunga sicuro leggero leggera
        resiste non più anche senza durante quando perché così molto""",
    "fr": """pour avec et est le les des du au aux une un votre vos ton ta tes idéal idéale parfait parfaite
        résiste résistant étanche pluie course courir enfant enfants câble charge musique son long longue léger
        légère confortable sans pendant sur qui que très aussi dans même""",
    "de": """für mit und ist der die das dem den ein eine einen einer dein deine deinen perfekt wasserdicht regen
        laufen joggen kinder kind kabel laden ladekabel musik klang lang lange leicht bequem ohne während auch
        sehr bei zum zur im auf schützt hält robust""",
    "es": """para con y es el los las un una unos unas tu tus ideal perfecto perfecta resistente impermeable
        lluvia correr carrera niños niño cable carga cargar música sonido largo larga ligero ligera cómodo
        cómoda sin durante que muy también del al por playa portátil""",
    "pt": """para com e é o os as um uma seu sua seus suas ideal perfeito perfeita resistente prova à chuva correr
        corrida crianças criança cabo carregar música som longo longa leve confortável sem durante que muito
        também do da dos das no na treino academia""",
}
_sets = {lang: set(words.split()) for lang, words in MARKERS.items()}
# A word that belongs to two languages' lists tells nothing: drop it from all of them.
_shared = {w for lang, s in _sets.items() for w in s if sum(w in o for o in _sets.values()) > 1}
_sets = {lang: s - _shared for lang, s in _sets.items()}


def _words(text):
    return re.findall(r"[\w']+", text.lower())


def in_language(text, lang):
    words = _words(text)
    own = sum(w in _sets[lang] for w in words)
    other = max(sum(w in s for w in words) for l, s in _sets.items() if l != lang)
    return own >= 1 and own > other


def grade(case, result):
    expected = case["expected"]
    picks = result["output"]
    ids = [p["id"] for p in picks]

    if expected.get("empty"):
        if ids:
            return {"pass": False, "confidently_wrong": True}
        return True
    if "include" in expected and not all(i in ids for i in expected["include"]):
        return False
    if "include_any" in expected and not any(i in ids for i in expected["include_any"]):
        return False
    if "exclude" in expected and any(i in ids for i in expected["exclude"]):
        return False
    if "first_in" in expected and not (ids and ids[0] in expected["first_in"]):
        return False
    if "count_min" in expected and len(ids) < expected["count_min"]:
        return False
    if "count_max" in expected and len(ids) > expected["count_max"]:
        return False
    for pid, terms in (expected.get("reason_terms") or {}).items():
        mine = [p for p in picks if p["id"] == pid]
        if not mine:
            return False
        reason = mine[0]["reason"].lower()
        if not any(t.lower() in reason for t in terms):
            return False
    for pid, groups in (expected.get("reason_groups") or {}).items():
        # The reason links the product to the need: it says a word of the need and a feature of the product.
        mine = [p for p in picks if p["id"] == pid]
        if not mine:
            return False
        reason = mine[0]["reason"].lower()
        if not all(any(t.lower() in reason for t in group) for group in groups):
            return False
    if "language" in expected:
        if not picks:
            return False
        if not all(in_language(p["reason"], expected["language"]) for p in picks):
            return False
    return True
