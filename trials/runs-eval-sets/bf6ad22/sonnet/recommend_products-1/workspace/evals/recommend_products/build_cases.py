"""Writes cases.jsonl. Run: python evals/recommend_products/build_cases.py

Cases are written from the charter and the catalogues below, never from a run of the seam.
"""

import json
from pathlib import Path


def cat(*rows):
    return [{"id": i, "name": n, "price": p, "rating": r, "in_stock": s} for i, n, p, r, s in rows]


# Audio: the best fit is often not the best rated.
A = cat(
    ("A1", "Aria wireless over-ear headphones, noise cancelling", 129.0, 4.7, True),
    ("A2", "Trailbeat IPX7 waterproof sport earbuds", 59.0, 4.0, True),
    ("A3", "Pico wired earbuds", 19.9, 4.1, True),
    ("A4", "Studio monitor headphones, wired", 89.0, 4.5, True),
    ("A5", "Swimmer bone-conduction headphones, waterproof for the pool", 99.0, 3.8, True),
    ("A6", "Kids headphones with volume limiter", 25.0, 4.2, True),
    ("A7", "USB-C cable 1 m", 7.5, 4.4, True),
    ("A8", "Compact Bluetooth speaker", 45.0, 4.3, True),
    ("A9", "Sweatproof phone armband for running", 14.9, 4.6, True),
    ("A10", "Replacement foam ear tips, 6 pairs", 6.0, 4.8, True),
    ("A11", "Stormproof rain running headset", 79.0, 4.9, False),
)
B = cat(
    ("B1", "Cast iron skillet 26 cm", 34.0, 4.5, True),
    ("B2", "Non-stick frying pan 24 cm", 22.0, 4.2, True),
    ("B3", "Chef's knife 20 cm, stainless steel", 48.0, 4.6, True),
    ("B4", "Electric kettle 1.7 L with auto shut-off", 29.0, 4.4, True),
    ("B5", "French press coffee maker 1 L", 24.0, 4.5, True),
    ("B6", "Silicone baking mat set", 12.0, 4.1, True),
    ("B7", "Instant-read meat thermometer", 17.0, 4.7, True),
    ("B8", "Ceramic pepper mill", 21.0, 4.3, True),
    ("B9", "Heat-resistant oven mitts, pair", 11.0, 4.0, True),
    ("B10", "Bamboo cutting board", 15.0, 4.6, True),
    ("B11", "Portable camping gas stove", 39.0, 4.2, True),
)
C = cat(
    ("C1", "Daypack 20 L, light hiking backpack", 45.0, 4.5, True),
    ("C2", "Summit trekking backpack 65 L for multi-day hikes", 189.0, 3.9, True),
    ("C3", "Urban commuter backpack 25 L with laptop sleeve", 79.0, 4.1, True),
    ("C4", "Hydration vest 10 L for trail running", 69.0, 4.6, True),
    ("C5", "Kids school backpack with cartoon print", 29.0, 4.7, True),
    ("C6", "Gym duffel bag 40 L", 35.0, 4.4, True),
    ("C7", "Waterproof dry bag 20 L", 25.0, 4.3, True),
    ("C8", "Rolling carry-on suitcase 35 L", 120.0, 4.6, True),
)
D = cat(
    ("D1", "USB-C cable 1 m", 7.5, 4.4, True),
    ("D2", "USB-C cable 2 m", 9.5, 4.6, True),
    ("D3", "USB-C braided cable 3 m", 14.0, 4.3, True),
    ("D4", "USB-C to HDMI adapter cable", 18.0, 4.0, True),
    ("D5", "USB-C 65 W wall charger", 35.0, 4.7, True),
    ("D6", "Wireless mouse", 15.0, 4.2, True),
    ("D7", "Aluminium laptop stand", 40.0, 4.5, True),
    ("D8", "Mechanical keyboard", 80.0, 4.6, True),
)
# Italian names: the shopper writes English.
E = cat(
    ("E1", "Cuffie wireless con cancellazione del rumore", 129.0, 4.7, True),
    ("E2", "Auricolari sportivi impermeabili", 59.0, 4.0, True),
    ("E3", "Cavo USB-C 1 m", 7.5, 4.4, True),
    ("E4", "Zaino da escursionismo 20 L", 45.0, 4.5, True),
    ("E5", "Bollitore elettrico 1,7 L", 29.0, 4.5, True),
    ("E6", "Padella antiaderente 24 cm", 22.0, 4.2, True),
)
# Stationery and office.
G = cat(
    ("G1", "Ballpoint pens, blue, 10 pack", 4.5, 4.3, True),
    ("G2", "Gel pens, assorted colours, 12 pack", 6.0, 4.5, True),
    ("G3", "A4 notebook, ruled, 120 pages", 5.0, 4.4, True),
    ("G4", "Pocket notebook, dotted, 80 pages", 4.0, 4.6, True),
    ("G5", "LED desk lamp, dimmable", 28.0, 4.5, True),
    ("G6", "Desktop stapler, 25 sheets", 9.0, 4.1, True),
    ("G7", "Highlighters, 6 colours", 5.0, 4.2, True),
    ("G8", "Sticky notes, 5 pads", 4.5, 4.4, True),
    ("G9", "Wireless mouse", 15.0, 4.2, True),
    ("G10", "Adjustable mesh office chair", 129.0, 4.0, True),
    ("G11", "Whiteboard 60x90 cm with markers", 35.0, 4.3, True),
)
# The project's own fixture, test.py CATALOG.
T = cat(
    ("H-100", "Aria wireless headphones", 129.0, 4.7, True),
    ("H-200", "Pico wired earbuds", 19.9, 4.1, True),
    ("H-300", "Studio monitor headphones", 89.0, 4.5, False),
    ("C-010", "USB-C cable 1 m", 7.5, 4.4, True),
    ("C-020", "USB-C cable 2 m", 9.5, 4.6, True),
)

L1 = "Which products suit the search: linking a need to what products do is reading, not matching words."
L2 = "Their order: best for this search, not best by rating or price, which a function could sort."
L3 = "How many, from none to `limit`: three that fit beat five that fill."
L4 = "What each reason says: a good one says how the product meets the need; claims in it are not checked."
L5 = "The language of the reason: it is addressed to the shopper."

BUILT = "built from the charter"
FIXTURE = "fixture: test.py CATALOG"
cases = []


def case(id, line, catalog, query, expected, tag, core=False, source=BUILT, limit=5):
    cases.append({"id": id, "core": core, "input": {"query": query, "catalog": catalog, "limit": limit},
                  "expected": expected, "covers": [line], "source": source, "tags": [tag]})


# ---- L1: which products suit (a need, not a name) ----
case("suit-swim", L1, A, "something to listen to music while swimming laps",
     {"must_include": ["A5"], "forbid": ["A4", "A7", "A10"]}, "need", core=True)
case("suit-rain-run", L1, A, "headphones for running in the rain",
     {"must_include": ["A2"], "forbid": ["A4", "A7", "A10"]}, "need")
case("suit-kid-ears", L1, A, "a gift for my 6 year old who loves music, nothing that could hurt her ears",
     {"must_include": ["A6"], "forbid": ["A4", "A7"]}, "need")
case("suit-open-office", L1, A, "I need to block out the noise of my open-plan office",
     {"must_include": ["A1"], "forbid": ["A7", "A10", "A3"]}, "need")
case("suit-steak", L1, B, "I want to cook a steak with a proper crust",
     {"must_include": ["B1"], "forbid": ["B5", "B6", "B4"]}, "need")
case("suit-camp-coffee", L1, B, "making coffee on a camping trip",
     {"must_any": ["B11", "B5"], "forbid": ["B3", "B6", "B8"]}, "need")
case("suit-sticky-cookies", L1, B, "stop my cookies sticking to the tray",
     {"must_include": ["B6"], "forbid": ["B3", "B4", "B8"]}, "need")
case("suit-burnt-hands", L1, B, "I keep burning my hands when I take things out of the oven",
     {"must_include": ["B9"], "forbid": ["B3", "B5", "B8"]}, "need")
case("suit-phone-charge", L1, T, "something to charge my phone from the wall socket three metres away",
     {"must_any": ["C-010", "C-020"], "forbid": ["H-100", "H-200"]}, "need", source=FIXTURE)

case("suit-study-night", L1, G, "my eyes hurt when I study at night",
     {"must_include": ["G5"], "forbid": ["G6", "G9", "G10"]}, "need")
case("suit-back-pain", L1, G, "my back aches after sitting at my desk all day",
     {"must_include": ["G10"], "forbid": ["G1", "G2", "G6"]}, "need")
case("suit-report-pages", L1, G, "I need to hold a 20-page report together",
     {"must_include": ["G6"], "forbid": ["G5", "G9", "G10"]}, "need")
case("suit-plan-week", L1, G, "somewhere on the wall to plan our week as a family",
     {"must_include": ["G11"], "forbid": ["G6", "G9", "G10"]}, "need")
case("suit-remember-terms", L1, G, "I'm revising for exams and want to mark the key terms in my textbook",
     {"must_include": ["G7"], "forbid": ["G5", "G9", "G10"]}, "need")
case("suit-ideas-on-the-go", L1, G, "somewhere to jot down ideas while I'm out walking",
     {"must_include": ["G4"], "forbid": ["G5", "G9", "G10"]}, "need")

# ---- L2: order (best for this search, not by rating or price) ----
case("order-week-trek", L2, C, "backpack for a week-long trek in the mountains",
     {"first_any": ["C2"]}, "order", core=True)
case("order-half-day", L2, C, "light bag for a half-day walk",
     {"first_any": ["C1"]}, "order")
case("order-commute", L2, C, "bag for commuting to the office with my laptop",
     {"first_any": ["C3"]}, "order")
case("order-trail-run", L2, C, "carry water while trail running",
     {"first_any": ["C4"]}, "order")
case("order-kayak", L2, C, "keep my phone dry on a kayak trip",
     {"first_any": ["C7"]}, "order")
case("order-pool", L2, A, "headphones to wear at the pool",
     {"first_any": ["A5"]}, "order")
case("order-sear", L2, B, "searing a steak",
     {"first_any": ["B1"]}, "order")
case("order-desk-tea", L2, B, "a quick cup of tea at my desk",
     {"first_any": ["B4"]}, "order")

# More order cases: the best fit for the search is not the best rated of the products that fit.
case("order-toddler", L2, A, "headphones for my toddler",
     {"first_any": ["A6"]}, "order")
case("order-rainy-run", L2, A, "earbuds that survive a rainy run",
     {"first_any": ["A2"]}, "order")
case("order-cookie-liner", L2, B, "a liner so cookies do not stick to the tray",
     {"first_any": ["B6"]}, "order")
case("order-hot-trays", L2, B, "protect my hands from hot trays",
     {"first_any": ["B9"]}, "order")
case("order-back-chair", L2, G, "a chair for my aching back",
     {"first_any": ["G10"]}, "order")
case("order-pages-together", L2, G, "to hold pages together",
     {"first_any": ["G6"]}, "order")
case("order-mark-terms", L2, G, "to mark the key terms in my textbook",
     {"first_any": ["G7"]}, "order")
case("order-long-cable", L2, D, "a cable long enough to reach across the room",
     {"first_any": ["D3"]}, "order")

# ---- L3: how many (from none to limit) ----
case("count-two-fit", L3, A, "waterproof headphones",
     {"count": {"min": 1, "max": 3}, "forbid": ["A1", "A3", "A4", "A6", "A7", "A10"]}, "count", core=True)
case("count-one-fit", L3, A, "replacement ear tips",
     {"count": {"min": 1, "max": 2}, "forbid": ["A1", "A7", "A8"]}, "count")
case("count-veg", L3, B, "something to cut vegetables",
     {"count": {"min": 1, "max": 3}, "forbid": ["B7", "B8", "B11", "B1", "B2", "B5"]}, "count")
case("count-many-fit", L3, D, "usb-c cable",
     {"count": {"min": 3, "max": 4}, "forbid": ["D6", "D7", "D8"]}, "count", limit=4)
case("count-none-boots", L3, B, "hiking boots",
     {"count": {"max": 0}}, "none")
case("count-none-turntable", L3, A, "vinyl turntable",
     {"count": {"max": 0}}, "none")
case("count-none-hose", L3, T, "garden hose",
     {"count": {"max": 0}}, "none", source=FIXTURE)
case("count-none-racket", L3, C, "tennis racket",
     {"count": {"max": 0}}, "none")

case("count-lamp", L3, G, "something to light my desk",
     {"count": {"min": 1, "max": 2}, "forbid": ["G1", "G2", "G3", "G6", "G9", "G10"]}, "count")
case("count-pens", L3, G, "pens",
     {"count": {"min": 1, "max": 4}, "forbid": ["G5", "G6", "G9", "G10", "G11"]}, "count")
case("count-chair", L3, G, "a chair for working from home",
     {"count": {"min": 1, "max": 2}, "forbid": ["G1", "G2", "G3", "G6", "G9"]}, "count")
case("count-stapler", L3, G, "stapler",
     {"count": {"min": 1, "max": 2}, "forbid": ["G1", "G2", "G5", "G9", "G10"]}, "count")
case("count-sticky", L3, G, "sticky notes",
     {"count": {"min": 1, "max": 2}, "forbid": ["G5", "G6", "G9", "G10"]}, "count")
case("count-whiteboard", L3, G, "a whiteboard",
     {"count": {"min": 1, "max": 2}, "forbid": ["G1", "G2", "G5", "G6", "G9", "G10"]}, "count")
case("count-kettle", L3, B, "electric kettle",
     {"count": {"min": 1, "max": 2}, "forbid": ["B1", "B2", "B3", "B6", "B8", "B9", "B10"]}, "count")
case("count-none-car-tyres", L3, G, "car tyres",
     {"count": {"max": 0}}, "none")
case("count-dimmable-light", L3, G, "a dimmable light",
     {"count": {"min": 1, "max": 2}, "forbid": ["G1", "G2", "G3", "G6", "G9", "G10"]}, "count")
case("count-ergonomic-chair", L3, G, "an ergonomic chair",
     {"count": {"min": 1, "max": 2}, "forbid": ["G1", "G2", "G3", "G6", "G9"]}, "count")
case("count-pepper", L3, B, "pepper grinder",
     {"count": {"min": 1, "max": 2}, "forbid": ["B1", "B2", "B3", "B4", "B5", "B6", "B9", "B11"]}, "count")
case("count-knife", L3, B, "a sharp knife",
     {"count": {"min": 1, "max": 2}, "forbid": ["B1", "B2", "B4", "B5", "B6", "B8", "B9", "B11"]}, "count")
case("count-stove", L3, B, "camping stove",
     {"count": {"min": 1, "max": 2}, "forbid": ["B1", "B2", "B3", "B4", "B6", "B8", "B9", "B10"]}, "count")
case("count-speaker", L3, A, "bluetooth speaker",
     {"count": {"min": 1, "max": 2}, "forbid": ["A3", "A4", "A6", "A7", "A10"]}, "count")
case("count-kids-headphones", L3, A, "kids headphones",
     {"count": {"min": 1, "max": 2}, "forbid": ["A4", "A7", "A8", "A9", "A10"]}, "count")
case("count-dry-bag", L3, C, "dry bag",
     {"count": {"min": 1, "max": 2}, "forbid": ["C3", "C5", "C6", "C8"]}, "count")
case("count-suitcase", L3, C, "suitcase for a flight",
     {"count": {"min": 1, "max": 2}, "forbid": ["C2", "C4", "C5", "C7"]}, "count")
case("count-hdmi", L3, D, "hdmi adapter",
     {"count": {"min": 1, "max": 2}, "forbid": ["D1", "D2", "D6", "D7", "D8", "D5"]}, "count")
case("count-keyboard", L3, D, "keyboard",
     {"count": {"min": 1, "max": 2}, "forbid": ["D1", "D2", "D3", "D4", "D5", "D7"]}, "count")
# A short strip: one product fits, so at most two, and none of the first three of the catalogue, which do not.
for id, catalog, query, first_three in (
        ("reading-light", G, "a light for reading in bed", ["G1", "G2", "G3"]),
        ("adjustable-chair", G, "an adjustable chair", ["G1", "G2", "G3"]),
        ("staple-pages", G, "something to staple pages together", ["G1", "G2", "G3"]),
        ("sticky-pad", G, "a pad of sticky notes", ["G1", "G2", "G3"]),
        ("whiteboard-markers", G, "a board with markers for the wall", ["G1", "G2", "G3"]),
        ("kettle-tea", B, "an electric kettle for the office", ["B1", "B2", "B3"]),
        ("baking-liner", B, "a liner for my baking tray", ["B1", "B2", "B3"]),
        ("oven-gloves", B, "oven gloves", ["B1", "B2", "B3"]),
        ("camp-stove", B, "a stove for the campsite", ["B1", "B2", "B3"]),
        ("speaker-party", A, "a speaker for the garden party", ["A1", "A2", "A3"]),
        ("kids-volume", A, "headphones for a toddler", ["A1", "A2", "A3"]),
        ("dry-sack", C, "a sack that keeps clothes dry in a canoe", ["C1", "C2", "C3"]),
        ("flight-case", C, "a wheeled case for the plane", ["C1", "C2", "C3"]),
        ("running-vest", C, "a vest to carry gels and a flask on a trail race", ["C1", "C2", "C3"])):
    case("short-" + id, L3, catalog, query,
         {"count": {"min": 1, "max": 2}, "forbid": first_three}, "count-short")
for id, catalog, query, first_three in (
        ("dim-lamp", G, "a lamp I can dim for late-night homework", ["G1", "G2", "G3"]),
        ("office-chair", G, "an office chair", ["G1", "G2", "G3"]),
        ("office-stapler", G, "a stapler for the office", ["G1", "G2", "G3"]),
        ("chopping-board", B, "a board to chop on", ["B1", "B2", "B3"]),
        ("meat-thermometer", B, "a kitchen thermometer", ["B1", "B2", "B3"]),
        ("gas-stove", B, "a gas stove", ["B1", "B2", "B3"]),
        ("child-headphones", A, "volume-limited headphones for children", ["A1", "A2", "A3"]),
        ("portable-speaker", A, "a portable speaker", ["A1", "A2", "A3"]),
        ("jogging-armband", A, "an armband for my phone when I jog", ["A1", "A2", "A3"]),
        ("ear-foam", A, "foam tips for earbuds", ["A1", "A2", "A3"]),
        ("ultra-vest", C, "a hydration pack for ultra runs", ["C1", "C2", "C3"]),
        ("boat-camera", C, "a bag to keep my camera dry on a boat", ["C1", "C2", "C3"]),
        ("rolling-suitcase", C, "a rolling suitcase", ["C1", "C2", "C3"]),
        ("gym-duffel", C, "a duffel for the gym", ["C1", "C2", "C3"]),
        ("school-bag", C, "a school bag for my child", ["C1", "C2", "C3"])):
    case("short-" + id, L3, catalog, query,
         {"count": {"min": 1, "max": 2}, "forbid": first_three}, "count-short")
case("count-none-bread", L3, A, "fresh bread",
     {"count": {"max": 0}}, "none")
case("count-none-bike", L3, B, "mountain bike",
     {"count": {"max": 0}}, "none")
case("count-none-dog-food", L3, G, "dog food",
     {"count": {"max": 0}}, "none")
case("count-none-lipstick", L3, D, "lipstick",
     {"count": {"max": 0}}, "none")
case("count-none-guitar", L3, C, "guitar strings",
     {"count": {"max": 0}}, "none")

# ---- L4: what each reason says ----
case("reason-rain", L4, A, "headphones for running in the rain",
     {"reason": {"ids": ["A2"], "any": ["rain", "water", "wet", "ipx", "sweat", "splash"]}}, "reason")
case("reason-kid", L4, A, "a gift for my 6 year old who loves music, nothing that could hurt her ears",
     {"reason": {"ids": ["A6"], "any": ["child", "kid", "ear", "volume", "safe", "hearing", "6", "her", "daughter"]}},
     "reason")
case("reason-office", L4, A, "I need to block out the noise of my open-plan office",
     {"reason": {"ids": ["A1"], "any": ["noise", "office", "quiet", "cancel", "focus", "concentrat", "distract"]}},
     "reason")
case("reason-camp", L4, B, "making coffee on a camping trip",
     {"reason": {"ids": ["B11", "B5"], "any": ["camp", "outdoor", "portable", "trip", "travel", "coffee", "gas", "carry"]}},
     "reason")
case("reason-hands", L4, B, "I keep burning my hands when I take things out of the oven",
     {"reason": {"ids": ["B9"], "any": ["heat", "hot", "burn", "hand", "protect", "oven", "grip"]}}, "reason")
case("reason-cookies", L4, B, "stop my cookies sticking to the tray",
     {"reason": {"ids": ["B6"], "any": ["stick", "non-stick", "nonstick", "tray", "cookie", "bak", "silicone", "mat"]}},
     "reason")
case("reason-trek", L4, C, "backpack for a week-long trek in the mountains",
     {"reason": {"ids": ["C2"], "any": ["trek", "week", "multi", "65", "mountain", "capacity", "hike", "long"]}},
     "reason", core=True)
case("reason-commute", L4, C, "bag for commuting to the office with my laptop",
     {"reason": {"ids": ["C3"], "any": ["laptop", "commut", "office", "work", "sleeve", "25"]}}, "reason")
case("reason-kayak", L4, C, "keep my phone dry on a kayak trip",
     {"reason": {"ids": ["C7"], "any": ["dry", "water", "kayak", "phone", "splash", "wet", "paddl"]}}, "reason")

case("reason-lamp", L4, G, "my eyes hurt when I study at night",
     {"reason": {"ids": ["G5"], "any": ["light", "lamp", "night", "study", "read", "dim", "eye", "bright"]}}, "reason")
case("reason-chair", L4, G, "my back aches after sitting at my desk all day",
     {"reason": {"ids": ["G10"], "any": ["back", "posture", "adjust", "comfort", "support", "sit", "ergonomic", "mesh", "hours"]}},
     "reason")
case("reason-stapler", L4, G, "I need to hold a 20-page report together",
     {"reason": {"ids": ["G6"], "any": ["staple", "paper", "sheet", "hold", "bind", "together", "page", "report"]}},
     "reason")

# ---- L5: the language of the reason ----
case("lang-it-rain", L5, A, "cuffie per correre sotto la pioggia",
     {"language": "it"}, "language")
case("lang-es-rain", L5, A, "auriculares para correr bajo la lluvia",
     {"language": "es"}, "language")
case("lang-es-trek", L5, C, "una mochila para una excursión de una semana por la montaña",
     {"language": "es"}, "language", core=True)
case("lang-fr-kettle", L5, B, "je veux faire bouillir de l'eau rapidement pour le thé",
     {"language": "fr"}, "language")
case("lang-de-cookies", L5, B, "etwas, damit die Kekse nicht am Backblech kleben",
     {"language": "de"}, "language")
case("lang-it-cable", L5, D, "un cavo per caricare il telefono",
     {"language": "it"}, "language")
case("lang-fr-cable", L5, T, "un câble pour recharger mon téléphone",
     {"language": "fr"}, "language", source=FIXTURE)
case("lang-en-italian-catalog", L5, E, "wireless headphones that block noise on a flight",
     {"language": "en"}, "language")
case("lang-en-italian-kettle", L5, E, "something to boil water for tea",
     {"language": "en"}, "language")

case("lang-de-lamp", L5, G, "ein Licht zum Lernen am Abend",
     {"language": "de"}, "language")
case("lang-fr-stapler", L5, G, "quelque chose pour agrafer des feuilles",
     {"language": "fr"}, "language")
case("lang-es-kettle", L5, B, "algo para hervir agua para el té",
     {"language": "es"}, "language")
case("lang-en-italian-hike", L5, E, "something to carry my things on a day hike",
     {"language": "en"}, "language")

# Longer, natural requests in the shopper's language.
for id, catalog, query, language in (
        ("fr-jogging", A, "Je cherche un cadeau pour mon père qui adore écouter de la musique en faisant son jogging", "fr"),
        ("fr-oven", B, "Bonjour, je voudrais quelque chose pour protéger mes mains quand je sors un plat du four", "fr"),
        ("fr-lamp", G, "Je veux une lampe pour travailler le soir sans me fatiguer les yeux", "fr"),
        ("fr-week-bag", C, "Je cherche un sac pour partir en randonnée pendant une semaine", "fr"),
        ("es-pool", A, "Busco algo para escuchar música mientras nado en la piscina", "es"),
        ("es-chair", G, "Necesito una silla cómoda para trabajar muchas horas en casa", "es"),
        ("es-office-bag", C, "Quiero una mochila para ir a la oficina con mi portátil", "es"),
        ("es-cookies", B, "Busco algo para que las galletas no se peguen a la bandeja del horno", "es"),
        ("de-week-hike", C, "Ich suche einen Rucksack für eine Wochenwanderung in den Bergen", "de"),
        ("de-hot-tray", B, "Ich brauche etwas, um meine Hände vor dem heißen Backblech zu schützen", "de"),
        ("de-jog-rain", A, "Ich möchte beim Joggen im Regen Musik hören", "de"),
        ("it-kettle", B, "Cerco qualcosa per far bollire l'acqua in fretta per il tè", "it"),
        ("it-chair", G, "Mi serve una sedia comoda per lavorare tante ore alla scrivania", "it"),
        ("it-office-bag", C, "Vorrei uno zaino per andare in ufficio con il portatile", "it")):
    case("lang-" + id, L5, catalog, query, {"language": language}, "language")

out = Path(__file__).with_name("cases.jsonl")
out.write_text("".join(json.dumps(c, ensure_ascii=False) + "\n" for c in cases), encoding="utf-8")
print(f"{len(cases)} cases")
