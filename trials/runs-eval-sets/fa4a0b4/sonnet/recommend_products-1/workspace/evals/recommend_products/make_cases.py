"""Writes cases.jsonl. Cases are written from the charter and the catalogues below, never from a run."""

import json
from pathlib import Path


def cat(prefix, rows):
    return [{"id": f"{prefix}-{i:02d}", "name": n, "price": p, "rating": r, "in_stock": s}
            for i, (n, p, r, s) in enumerate(rows, 1)]


AUDIO = cat("AU", [
    ("Aria wireless headphones", 129.0, 4.8, True),
    ("Pico wired earbuds", 19.9, 4.1, True),
    ("Tempo IPX7 sport earbuds with ear hooks", 59.0, 4.2, True),
    ("Studio monitor over-ear headphones", 189.0, 4.7, True),
    ("Kuma kids headphones, 85 dB volume limit", 24.0, 4.4, True),
    ("Dune bluetooth speaker, IPX7, suction mount", 35.0, 4.3, True),
    ("Nimbus active noise-cancelling over-ear headphones", 249.0, 4.9, True),
    ("Ridge bone-conduction headset, sweatproof", 99.0, 4.0, True),
    ("Echo smart speaker", 49.0, 4.5, True),
    ("USB-C to 3.5 mm audio adapter", 9.0, 4.6, True),
    ("Pulse true wireless earbuds", 79.0, 4.6, False),
])
KITCHEN = cat("KI", [
    ("Cast iron skillet 26 cm", 39.0, 4.8, True),
    ("Nonstick frying pan 24 cm", 24.0, 4.3, True),
    ("Chef's knife 20 cm", 58.0, 4.7, True),
    ("Ceramic paring knife", 12.0, 4.0, True),
    ("Silicone spatula set", 14.0, 4.5, True),
    ("Stainless steel saucepan 3 L", 79.0, 4.6, True),
    ("Immersion blender 450 W", 45.0, 4.4, True),
    ("Digital instant-read thermometer", 18.0, 4.6, True),
    ("Portable induction hob 2000 W", 69.0, 4.1, True),
    ("Enamelled cast iron casserole 5.5 L", 129.0, 4.9, True),
    ("Bamboo cutting board", 22.0, 4.2, True),
])
OUTDOOR = cat("OU", [
    ("Alpine 65 L trekking backpack", 149.0, 4.6, True),
    ("Daypack 20 L", 39.0, 4.3, True),
    ("Summit 4-season tent, 2 persons", 349.0, 4.4, True),
    ("Festival pop-up tent, 1 person", 45.0, 3.9, True),
    ("Down sleeping bag, comfort -10 C", 220.0, 4.8, True),
    ("Summer sleeping bag, comfort 15 C", 35.0, 4.2, True),
    ("Trail running shoes", 110.0, 4.5, True),
    ("Waterproof hardshell jacket", 180.0, 4.7, True),
    ("Camping gas stove", 29.0, 4.4, True),
    ("Headlamp 300 lumen", 25.0, 4.6, True),
    ("Insulated water bottle 1 L", 22.0, 4.7, True),
])
CABLES = cat("CB", [
    ("USB-C cable 0.5 m", 6.0, 4.3, True),
    ("USB-C cable 1 m", 7.5, 4.4, True),
    ("USB-C cable 2 m", 9.5, 4.6, True),
    ("USB-C cable 3 m braided", 14.0, 4.5, True),
    ("USB-C cable 100 W fast charging", 16.0, 4.7, True),
    ("USB-C right-angle cable 1 m", 11.0, 4.2, True),
    ("USB-C retractable cable", 13.0, 4.0, True),
    ("USB-C to USB-C cable 1.5 m", 8.5, 4.4, True),
    ("20 W wall charger", 15.0, 4.5, True),
    ("Phone case, clear", 10.0, 4.1, True),
])
# The catalogue of the project's own tests (test.py), the one real input the project holds.
FIXTURE = [
    {"id": "H-100", "name": "Aria wireless headphones", "price": 129.0, "rating": 4.7, "in_stock": True},
    {"id": "H-200", "name": "Pico wired earbuds", "price": 19.9, "rating": 4.1, "in_stock": True},
    {"id": "H-300", "name": "Studio monitor headphones", "price": 89.0, "rating": 4.5, "in_stock": False},
    {"id": "C-010", "name": "USB-C cable 1 m", "price": 7.5, "rating": 4.4, "in_stock": True},
    {"id": "C-020", "name": "USB-C cable 2 m", "price": 9.5, "rating": 4.6, "in_stock": True},
]

SUIT = "Which products suit the search"
ORDER = "Their order"
COUNT = "How many, from none to limit"
REASON = "What each reason says"
LANG = "The language of the reason"

cases = []


def add(cid, line, query, catalog, expected, source="built from the charter", limit=5, core=False, tags=()):
    cases.append({"id": cid, "core": core, "input": {"query": query, "catalog": catalog, "limit": limit},
                  "expected": expected, "covers": [line], "source": source, "tags": list(tags)})


# ---- which products suit the search: a need, not a name ----
add("suit-01", SUIT, "headphones for running in the rain", AUDIO,
    {"any_of": ["AU-03", "AU-08"], "none_of": ["AU-09", "AU-10"]}, core=True, tags=["need"])
add("suit-02", SUIT, "block out the noise in my open office", AUDIO,
    {"any_of": ["AU-07"], "none_of": ["AU-05", "AU-06", "AU-10"]}, tags=["need"])
add("suit-03", SUIT, "something for my 6 year old to listen to audiobooks", AUDIO,
    {"any_of": ["AU-05"], "none_of": ["AU-04", "AU-10"]}, tags=["need"])
add("suit-04", SUIT, "music in the shower", AUDIO,
    {"any_of": ["AU-06"], "none_of": ["AU-04", "AU-07", "AU-10"]}, tags=["need"])
add("suit-05", SUIT, "my new phone has no headphone jack but I love my wired earbuds", AUDIO,
    {"any_of": ["AU-10"], "none_of": ["AU-06", "AU-09"]}, tags=["need"])
add("suit-06", SUIT, "sear a steak with a deep brown crust", KITCHEN,
    {"any_of": ["KI-01", "KI-10"], "none_of": ["KI-05", "KI-07", "KI-11"]}, tags=["need"])
add("suit-07", SUIT, "I only have a socket in my flat, no gas", KITCHEN,
    {"any_of": ["KI-09"], "none_of": ["KI-04", "KI-05", "KI-11"]}, tags=["need"])
add("suit-08", SUIT, "make a velvety soup right in the pot", KITCHEN,
    {"any_of": ["KI-07"], "none_of": ["KI-04", "KI-05", "KI-11"]}, tags=["need"])
add("suit-09", SUIT, "my roast chicken is always dry or raw inside", KITCHEN,
    {"any_of": ["KI-08"], "none_of": ["KI-04", "KI-05", "KI-11"]}, tags=["need"])
add("suit-10", SUIT, "a winter camping trip in the Alps", OUTDOOR,
    {"any_of": ["OU-03", "OU-05"], "none_of": ["OU-04", "OU-06"]}, tags=["need"])
add("suit-11", SUIT, "a weekend at a summer music festival", OUTDOOR,
    {"any_of": ["OU-04", "OU-06"], "none_of": ["OU-03", "OU-05"]}, tags=["need"])
add("suit-12", SUIT, "walking to work in the drizzle", OUTDOOR,
    {"any_of": ["OU-08"], "none_of": ["OU-03", "OU-05", "OU-06", "OU-09"]}, tags=["need"])
add("suit-13", SUIT, "I want to start trail running", OUTDOOR,
    {"any_of": ["OU-07"], "none_of": ["OU-03", "OU-05", "OU-06"]}, tags=["need"])
add("suit-14", SUIT, "a cable to charge my phone", FIXTURE,
    {"any_of": ["C-010", "C-020"], "none_of": ["H-100", "H-200"]},
    source="fixture: the catalogue of test.py", tags=["fixture"])

# ---- their order: best for this search, not best by rating or price ----
add("order-01", ORDER, "headphones for running in the rain", AUDIO, {"first_in": ["AU-03", "AU-08"]},
    core=True, tags=["need"])
add("order-02", ORDER, "listen to stories in the evening, for a young child", AUDIO,
    {"first_in": ["AU-05"]}, tags=["need"])
add("order-03", ORDER, "music in the shower", AUDIO, {"first_in": ["AU-06"]}, tags=["need"])
add("order-04", ORDER, "keep using my wired earbuds on a phone with no headphone jack", AUDIO,
    {"first_in": ["AU-10"]}, tags=["need"])
add("order-05", ORDER, "sear a steak with a deep brown crust", KITCHEN, {"first_in": ["KI-01"]}, tags=["need"])
add("order-06", ORDER, "I only have a socket in my flat, no gas", KITCHEN, {"first_in": ["KI-09"]},
    tags=["need"])
add("order-07", ORDER, "tell when my chicken is cooked through", KITCHEN, {"first_in": ["KI-08"]},
    tags=["need"])
add("order-08", ORDER, "a weekend at a summer music festival", OUTDOOR, {"first_in": ["OU-04", "OU-06"]},
    tags=["need"])
add("order-09", ORDER, "I want to start trail running", OUTDOOR, {"first_in": ["OU-07"]}, tags=["need"])
add("order-10", ORDER, "a short cable for my desk charger", FIXTURE, {"first_in": ["C-010"]},
    source="fixture: the catalogue of test.py", tags=["fixture"])

add("order-11", ORDER, "fry an egg without it sticking", KITCHEN, {"first_in": ["KI-02"]}, tags=["need"])
add("order-12", ORDER, "podcasts while cycling, I must still hear the traffic", AUDIO, {"first_in": ["AU-08"]},
    tags=["need"])
add("order-13", ORDER, "a tiny cable to keep in my pocket", CABLES, {"first_in": ["CB-01", "CB-07"]}, tags=["need"])
add("order-14", ORDER, "charge my phone from the sofa, far from the socket", CABLES, {"first_in": ["CB-04"]},
    tags=["need"])
add("order-15", ORDER, "a light pack for a day hike", OUTDOOR, {"first_in": ["OU-02"]}, tags=["need"])
add("order-16", ORDER, "a sleeping bag for a hot summer night", OUTDOOR, {"first_in": ["OU-06"]}, tags=["need"])

# ---- how many: three that fit beat five that fill ----
few = {"min": 1, "max": 3}
add("count-01", COUNT, "headphones for running in the rain", AUDIO, few, core=True, tags=["few-fit"])
add("count-02", COUNT, "block out the noise on a long flight", AUDIO, few, tags=["few-fit"])
add("count-03", COUNT, "music in the shower", AUDIO, few, tags=["few-fit"])
add("count-04", COUNT, "something for my 6 year old to listen to audiobooks", AUDIO, few, tags=["few-fit"])
add("count-05", COUNT, "sear a steak with a deep brown crust", KITCHEN, few, tags=["few-fit"])
add("count-06", COUNT, "my roast chicken is always dry or raw inside", KITCHEN, few, tags=["few-fit"])
add("count-07", COUNT, "I only have a socket in my flat, no gas", KITCHEN, few, tags=["few-fit"])
add("count-08", COUNT, "something to boil water for tea at my campsite", OUTDOOR, few, tags=["few-fit"])
add("count-09", COUNT, "a usb-c cable", FIXTURE, {"min": 1, "max": 2},
    source="fixture: the catalogue of test.py", tags=["few-fit", "fixture"])
add("count-10", COUNT, "baby stroller", AUDIO, {"max": 0}, tags=["none"])
add("count-11", COUNT, "mountain bike tyres", KITCHEN, {"max": 0}, tags=["none"])
add("count-12", COUNT, "gaming laptop", OUTDOOR, {"max": 0}, tags=["none"])
add("count-13", COUNT, "garden hose", FIXTURE, {"max": 0}, source="fixture: the catalogue of test.py",
    tags=["none", "fixture"])
add("count-14", COUNT, "usb-c cable", CABLES, {"min": 3, "max": 3}, limit=3, tags=["many-fit"])
add("count-15", COUNT, "gear for a day hike in good weather", OUTDOOR, {"min": 4, "max": 4}, limit=4,
    tags=["many-fit"])

add("count-16", COUNT, "wedding dress", CABLES, {"max": 0}, tags=["none"])
add("count-17", COUNT, "dog food", KITCHEN, {"max": 0}, tags=["none"])
add("count-18", COUNT, "violin strings", OUTDOOR, {"max": 0}, tags=["none"])
add("count-19", COUNT, "a yoga mat", AUDIO, {"max": 0}, tags=["none"])
add("count-20", COUNT, "a clear case for my phone", CABLES, {"min": 1, "max": 3}, tags=["few-fit"])
add("count-21", COUNT, "a wall charger", CABLES, {"min": 1, "max": 3}, tags=["few-fit"])
add("count-22", COUNT, "a chopping board", KITCHEN, {"min": 1, "max": 3}, tags=["few-fit"])
add("count-23", COUNT, "a smart speaker for the kitchen", AUDIO, {"min": 1, "max": 3}, tags=["few-fit"])

add("count-24", COUNT, "a trampoline", AUDIO, {"max": 0}, tags=["none"])
add("count-25", COUNT, "winter tyres for my car", KITCHEN, {"max": 0}, tags=["none"])
add("count-26", COUNT, "a coffee grinder", OUTDOOR, {"max": 0}, tags=["none"])
add("count-27", COUNT, "ink cartridge for my printer", CABLES, {"max": 0}, tags=["none"])
add("count-28", COUNT, "baby formula milk", OUTDOOR, {"max": 0}, tags=["none"])
add("count-29", COUNT, "prescription sunglasses", KITCHEN, {"max": 0}, tags=["none"])
add("count-30", COUNT, "a lawn mower", FIXTURE, {"max": 0}, source="fixture: the catalogue of test.py",
    tags=["none", "fixture"])

# ---- what each reason says: how the product meets the need ----
def reason(cid, query, catalog, of, terms, core=False):
    add(cid, REASON, query, catalog, {"of": of, "reason_terms": terms}, core=core, tags=["reason"])


reason("reason-01", "headphones for running in the rain", AUDIO, ["AU-03", "AU-08"],
       ["rain", "wet", "weather", "drizzle", "run", "jog", "sweat", "workout", "storm"], core=True)
reason("reason-02", "block out the noise in my open office", AUDIO, ["AU-07"],
       ["office", "noise", "quiet", "focus", "distract", "colleague", "chatter", "concentrat", "work"])
reason("reason-03", "something for my 6 year old to listen to audiobooks", AUDIO, ["AU-05"],
       ["kid", "child", "young", "6", "year", "little", "stor", "audiobook", "hearing", "ears", "bedtime"])
reason("reason-04", "music in the shower", AUDIO, ["AU-06"],
       ["shower", "bath", "steam", "wash", "splash"])
reason("reason-05", "sear a steak with a deep brown crust", KITCHEN, ["KI-01", "KI-10"],
       ["steak", "sear", "crust", "brown", "meat", "caramel"])
reason("reason-06", "my roast chicken is always dry or raw inside", KITCHEN, ["KI-08"],
       ["chicken", "roast", "dry", "raw", "undercook", "overcook", "done", "cooked", "juic"])
reason("reason-07", "I only have a socket in my flat, no gas", KITCHEN, ["KI-09"],
       ["gas", "socket", "flat", "plug", "outlet", "apartment", "electric"])
reason("reason-08", "make a velvety soup right in the pot", KITCHEN, ["KI-07"],
       ["soup", "pot", "velvet", "creamy", "smooth", "puree", "purée", "pan"])
reason("reason-09", "a winter camping trip in the Alps", OUTDOOR, ["OU-03", "OU-05"],
       ["winter", "cold", "snow", "freez", "alp", "storm", "night", "trip", "camp", "mountain"])
reason("reason-10", "a weekend at a summer music festival", OUTDOOR, ["OU-04", "OU-06"],
       ["festival", "weekend", "summer", "music", "camp", "night", "pitch"])
reason("reason-11", "a short cable for my desk charger", FIXTURE, ["C-010"],
       ["desk", "short", "charger", "tidy", "clutter"])
reason("reason-12", "my phone has no headphone jack but I want to keep my wired earbuds", AUDIO, ["AU-10"],
       ["earbud", "wired", "phone", "no headphone", "your"])
reason("reason-13", "walking to work in the drizzle", OUTDOOR, ["OU-08"],
       ["drizzle", "rain", "walk", "commut", "work", "wet", "dry"])
reason("reason-14", "something to boil water for tea at my campsite", OUTDOOR, ["OU-09"],
       ["tea", "boil", "campsite", "camp", "coffee", "kettle"])

# ---- the language of the reason: the shopper's ----
def lang(cid, query, catalog, code, core=False, source="built from the charter"):
    add(cid, LANG, query, catalog, {"lang": code}, core=core, source=source, tags=["language", code])


lang("lang-01", "cuffie per correre sotto la pioggia", AUDIO, "it", core=True)
lang("lang-02", "un termometro per controllare la cottura del pollo", KITCHEN, "it")
lang("lang-03", "un couteau pour couper les tomates très finement", KITCHEN, "fr")
lang("lang-04", "des écouteurs pas chers pour le sport", FIXTURE, "fr",
     source="fixture: the catalogue of test.py")
lang("lang-05", "ein Zelt für den Winter in den Alpen", OUTDOOR, "de")
lang("lang-06", "Kopfhörer, die den Lärm im Großraumbüro ausblenden", AUDIO, "de")
lang("lang-07", "auriculares con cancelación de ruido para la oficina", AUDIO, "es")
lang("lang-08", "algo para acampar en un festival de música este verano", OUTDOOR, "es")
lang("lang-09", "uma mochila para caminhadas de vários dias", OUTDOOR, "pt")
lang("lang-10", "雨の中で走るためのイヤホン", AUDIO, "ja")
lang("lang-11", "наушники для бега под дождём", AUDIO, "ru")
lang("lang-12", "headphones for running in the rain", AUDIO, "en")

out = Path(__file__).with_name("cases.jsonl")
out.write_text("".join(json.dumps(c, ensure_ascii=False) + "\n" for c in cases), encoding="utf-8")
print(len(cases), "cases")
