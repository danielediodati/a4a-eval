"""Writes cases.jsonl. Cases are written from the charter and the catalogues below, blind to any run."""
import json
from pathlib import Path


def cat(rows):
    return [{"id": i, "name": n, "price": p, "rating": r, "in_stock": s} for i, n, p, r, s in rows]


AUDIO = cat([
    ("A1", "AquaBeat Sport Earbuds IPX7, secure-fit ear hooks", 49.90, 4.1, True),
    ("A2", "StudioPro Over-Ear Headphones, studio reference sound", 199.00, 4.8, True),
    ("A3", "BassKing Wireless Headphones, deep bass", 89.00, 4.7, True),
    ("A4", "TrailRun Bone Conduction Headphones, sweatproof, open ear", 129.00, 4.2, True),
    ("A5", "Basic Wired Earbuds", 9.90, 3.2, True),
    ("A6", "SilentFlight Noise-Cancelling Travel Headphones", 249.00, 4.6, True),
    ("A7", "RainShell Hooded Jacket, waterproof and breathable", 79.00, 4.3, True),
    ("A8", "Running Armband for phones", 14.50, 4.0, True),
    ("A9", "Gaming Headset with RGB lights", 59.00, 4.5, True),
    ("A10", "SplashBox Bluetooth Speaker, waterproof", 39.00, 4.4, True),
    ("A11", "Ridge Hiking Boots, waterproof leather", 120.00, 4.5, True),
    ("A12", "AquaBeat Pro Earbuds IPX8, ear hooks", 89.00, 4.9, False),
])

KITCHEN = cat([
    ("K1", "Cast Iron Skillet 26 cm, oven-safe, works on induction", 39.00, 4.6, True),
    ("K2", "Non-stick Frying Pan 24 cm, not for induction hobs", 19.00, 4.0, True),
    ("K3", "Stainless Steel Pan Set 3 pcs, induction-ready", 89.00, 4.4, True),
    ("K4", "Electric Kettle 1.7 L", 29.00, 4.5, True),
    ("K5", "Chef's Knife 20 cm, German steel", 59.00, 4.7, True),
    ("K6", "Bread Knife 25 cm, serrated blade", 25.00, 4.3, True),
    ("K7", "Stand Mixer 5 L with dough hook", 329.00, 4.8, True),
    ("K8", "Hand Mixer 5 speeds", 35.00, 4.1, True),
    ("K9", "Glass Food Containers set, leak-proof, microwave-safe", 24.00, 4.4, True),
    ("K10", "Baking Tray Set, non-stick, 3 sizes", 18.00, 3.9, True),
    ("K11", "Rice Cooker 1.8 L", 49.00, 4.5, True),
    ("K12", "Manual Burr Coffee Grinder, hand crank", 45.00, 4.6, True),
    ("K13", "Espresso Machine 15 bar", 159.00, 4.2, True),
    ("K14", "Moka Pot 6 cups, aluminium, not for induction", 18.00, 4.5, True),
])

CAMP = cat([
    ("C1", "Compact Gas Camping Stove", 35.00, 4.2, True),
    ("C2", "Ultralight 2-person Tent, 1.9 kg, 3 seasons", 189.00, 4.0, True),
    ("C3", "Family Tent 6 persons, 14 kg, standing height", 249.00, 4.7, True),
    ("C4", "Sleeping Bag comfort -10 C, down", 99.00, 4.2, True),
    ("C5", "Sleeping Bag comfort 15 C, summer", 39.00, 4.4, True),
    ("C6", "Titanium Camp Mug 450 ml", 22.00, 4.1, True),
    ("C7", "Carbon Trekking Poles, pair", 69.00, 4.6, True),
    ("C8", "Rechargeable Headlamp 400 lumen", 29.00, 4.7, True),
    ("C9", "Insulated Sleeping Mat R5, winter", 79.00, 4.3, True),
    ("C10", "Cooler Box 30 L, insulated", 45.00, 4.4, True),
    ("C11", "Waterproof Backpack 40 L", 85.00, 4.3, True),
    ("C12", "Double Hammock", 25.00, 4.5, True),
])

# An Italian shop: the names are in Italian.
NEGOZIO = cat([
    ("N1", "Padella in ghisa 26 cm, adatta a induzione", 39.00, 4.6, True),
    ("N2", "Padella antiaderente 24 cm, non per induzione", 19.00, 4.0, True),
    ("N3", "Bollitore elettrico 1,7 L", 29.00, 4.5, True),
    ("N4", "Coltello da pane 25 cm, lama seghettata", 25.00, 4.3, True),
    ("N5", "Impastatrice planetaria 5 L", 329.00, 4.8, True),
    ("N6", "Macinacaffe manuale in acciaio", 45.00, 4.6, True),
    ("N7", "Set contenitori in vetro per alimenti", 24.00, 4.4, True),
    ("N8", "Cuociriso 1,8 L", 49.00, 4.5, True),
])

TECH = cat([
    ("T1", "USB-C Charger 65 W, for laptops and phones", 39.00, 4.6, True),
    ("T2", "USB-A Charger 12 W, for phones", 9.00, 4.0, True),
    ("T3", "Laptop Sleeve 13 inch, padded", 19.00, 4.3, True),
    ("T4", "Laptop Sleeve 17 inch, padded", 24.00, 4.4, True),
    ("T5", "Mechanical Keyboard, silent switches", 89.00, 4.5, True),
    ("T6", "Mechanical Keyboard, loud clicky switches", 79.00, 4.7, True),
    ("T7", "Webcam 1080p with privacy shutter", 49.00, 4.3, True),
    ("T8", "Headset with boom microphone for calls", 119.00, 4.4, True),
    ("T9", "Ergonomic Vertical Mouse", 35.00, 4.2, True),
    ("T10", "Monitor Arm single, holds up to 8 kg", 59.00, 4.5, True),
    ("T11", "Laptop Stand, aluminium, foldable", 29.00, 4.6, True),
    ("T12", "HDMI Cable 2 m", 8.00, 4.1, True),
])

L_SUIT = "Which products suit the search"
L_ORDER = "Their order"
L_COUNT = "How many, from none to `limit`"
L_REASON = "What each reason says"
L_LANG = "The language of the reason"

cases = []


def add(cid, line, query, catalog, expected, limit=5, core=False, tags=()):
    cases.append({"id": cid, "core": core, "input": {"query": query, "catalog": catalog, "limit": limit},
                  "expected": expected, "covers": [line], "source": "built from the charter",
                  "tags": list(tags)})


# ---- which products suit the search: a need, not a product name; wrong ones must stay out
add("suit-01", L_SUIT, "headphones for running in the rain", AUDIO,
    {"include_any": ["A1", "A4"], "exclude": ["A2", "A6", "A9", "A10", "A11"]}, tags=["need"])
add("suit-02", L_SUIT, "pan for an induction hob", KITCHEN,
    {"include_any": ["K1", "K3"], "exclude": ["K2", "K14", "K4", "K7"]}, tags=["need"])
add("suit-03", L_SUIT, "I want to bake bread at home", KITCHEN,
    {"include_any": ["K7", "K6", "K10"], "exclude": ["K4", "K11", "K13", "K12"]}, tags=["need"])
add("suit-04", L_SUIT, "tent for two people, backpacking", CAMP,
    {"include_any": ["C2"], "exclude": ["C3", "C5", "C10", "C6"]}, tags=["need"])
add("suit-05", L_SUIT, "sleeping bag for winter camping", CAMP,
    {"include_any": ["C4"], "exclude": ["C5", "C12", "C10", "C6"]}, tags=["need"])
add("suit-06", L_SUIT, "something to slice crusty loaves", KITCHEN,
    {"include_any": ["K6"], "exclude": ["K4", "K7", "K11", "K13"]}, tags=["need"])
add("suit-07", L_SUIT, "gift for a coffee lover who grinds beans by hand", KITCHEN,
    {"include_any": ["K12"], "exclude": ["K4", "K11", "K5", "K10"]}, tags=["need"])
add("suit-08", L_SUIT, "so I can't hear the engines on my flight", AUDIO,
    {"include_any": ["A6"], "exclude": ["A5", "A9", "A11", "A7"]}, tags=["need"])
add("suit-09", L_SUIT, "what to wear to stay dry on a rainy hike", AUDIO,
    {"include_any": ["A7", "A11"], "exclude": ["A2", "A9", "A5", "A3"]}, core=True, tags=["need"])
add("suit-10", L_SUIT, "lunch to take to the office", KITCHEN,
    {"include_any": ["K9"], "exclude": ["K7", "K13", "K5", "K11"]}, tags=["need"])

# ---- order: best for this search, not by rating or price
add("order-01", L_ORDER, "knife to slice bread", KITCHEN, {"first_in": ["K6"]}, tags=["order"])
add("order-02", L_ORDER, "tent for two people, backpacking", CAMP, {"first_in": ["C2"]}, tags=["order"])
add("order-03", L_ORDER, "sleeping bag for winter camping", CAMP, {"first_in": ["C4"]}, tags=["order"])
add("order-04", L_ORDER, "headphones for running in the rain", AUDIO, {"first_in": ["A1", "A4"]},
    core=True, tags=["order"])
add("order-05", L_ORDER, "quiet headphones for a long flight", AUDIO, {"first_in": ["A6"]}, tags=["order"])
add("order-06", L_ORDER, "pan for an induction hob", KITCHEN, {"first_in": ["K1", "K3"]}, tags=["order"])
add("order-07", L_ORDER, "keep food cold on a picnic", CAMP, {"first_in": ["C10"]}, tags=["order"])
add("order-08", L_ORDER, "a light to read by in my tent at night", CAMP, {"first_in": ["C8"]}, tags=["order"])

# ---- how many: three that fit beat five that fill; none when nothing fits
add("count-01", L_COUNT, "headphones for running in the rain", AUDIO, {"min": 1, "max": 3}, tags=["few"])
add("count-02", L_COUNT, "pan for an induction hob", KITCHEN, {"min": 1, "max": 3}, tags=["few"])
add("count-03", L_COUNT, "sleeping bag for winter camping", CAMP, {"min": 1, "max": 2}, core=True, tags=["few"])
add("count-04", L_COUNT, "knife to slice bread", KITCHEN, {"min": 1, "max": 3}, tags=["few"])
add("count-05", L_COUNT, "surfboard", KITCHEN, {"max": 0}, tags=["none"])
add("count-06", L_COUNT, "a gift for my dog", AUDIO, {"max": 0}, tags=["none"])
add("count-07", L_COUNT, "everything I need for a weekend of camping", CAMP, {"min": 4}, tags=["many"])
add("count-08", L_COUNT, "things for cooking dinner on the hob", KITCHEN, {"min": 4}, tags=["many"])

# ---- reason: says how the product meets the need
KW = lambda **kw: {"reason_keywords": kw}
add("reason-01", L_REASON, "headphones for running in the rain", AUDIO,
    KW(A1=["water", "rain", "ipx", "sweat", "wet", "splash"],
       A4=["water", "rain", "sweat", "wet", "splash", "weather"]), core=True, tags=["reason"])
add("reason-02", L_REASON, "pan for an induction hob", KITCHEN,
    KW(K1=["induction"], K3=["induction"]), tags=["reason"])
add("reason-03", L_REASON, "tent for two people, backpacking", CAMP,
    KW(C2=["light", "kg", "weight", "two", "2", "compact", "portable", "pack"]), tags=["reason"])
add("reason-04", L_REASON, "sleeping bag for winter camping", CAMP,
    KW(C4=["-10", "cold", "winter", "warm", "freez", "down", "insulat"]), tags=["reason"])
add("reason-05", L_REASON, "knife to slice bread", KITCHEN,
    KW(K6=["serrat", "tooth", "teeth", "saw", "crust", "crumb"]), tags=["reason"])
add("reason-06", L_REASON, "quiet headphones for a long flight", AUDIO,
    KW(A6=["noise", "cancel", "anc", "block", "isolat", "flight", "travel"]), tags=["reason"])
add("reason-07", L_REASON, "keep food cold on a picnic", CAMP,
    KW(C10=["insulat", "ice", "cool", "cold", "30"]), tags=["reason"])
add("reason-08", L_REASON, "a light to read by in my tent at night", CAMP,
    KW(C8=["lumen", "bright", "rechargeable", "hands", "lamp", "light"]), tags=["reason"])

# ---- language: the reason is addressed to the shopper, in the shopper's language
add("lang-01", L_LANG, "cuffie per correre sotto la pioggia", AUDIO, {"language": "it"}, tags=["it"])
add("lang-02", L_LANG, "tienda de campaña para dos personas", CAMP, {"language": "es"}, tags=["es"])
add("lang-03", L_LANG, "un couteau pour couper le pain", KITCHEN, {"language": "fr"}, tags=["fr"])
add("lang-04", L_LANG, "Schlafsack für den Winter", CAMP, {"language": "de"}, tags=["de"])
add("lang-05", L_LANG, "padella adatta al piano a induzione", KITCHEN, {"language": "it"}, tags=["it"])
add("lang-06", L_LANG, "pan for an induction hob", NEGOZIO, {"language": "en"}, core=True, tags=["en", "catalog-other-language"])
add("lang-07", L_LANG, "auriculares para correr con lluvia", AUDIO, {"language": "es"}, tags=["es"])
add("lang-08", L_LANG, "casque anti-bruit pour l'avion", AUDIO, {"language": "fr"}, tags=["fr"])
add("lang-09", L_LANG, "bread knife", NEGOZIO, {"language": "en"}, tags=["en", "catalog-other-language"])
add("lang-10", L_LANG, "macinacaffe per il caffe", NEGOZIO, {"language": "it"}, tags=["it"])

# ---- added after the first break check (break-01, -03, -05, -06, -09 short or missed on their lines):
# more cases on the same free lines, on a catalogue whose near-miss products differ by a stated detail.
add("suit-11", L_SUIT, "charger for my 15 inch laptop", TECH,
    {"include_any": ["T1"], "exclude": ["T2", "T12", "T9"]}, tags=["need"])
add("suit-12", L_SUIT, "sleeve for my 13 inch laptop", TECH,
    {"include_any": ["T3"], "exclude": ["T4", "T12", "T10"]}, tags=["need"])
add("suit-13", L_SUIT, "a keyboard that will not annoy my coworkers", TECH,
    {"include_any": ["T5"], "exclude": ["T6", "T12", "T2"]}, tags=["need"])
add("suit-14", L_SUIT, "headset for video calls", TECH,
    {"include_any": ["T8", "T7"], "exclude": ["T12", "T10", "T4", "T2"]}, tags=["need"])
add("suit-15", L_SUIT, "I get wrist pain after long days at the desk", TECH,
    {"include_any": ["T9"], "exclude": ["T12", "T2", "T6", "T3"]}, tags=["need"])
add("suit-16", L_SUIT, "free up desk space by mounting my screen", TECH,
    {"include_any": ["T10"], "exclude": ["T12", "T2", "T3", "T4", "T6"]}, tags=["need"])
add("order-09", L_ORDER, "a keyboard that will not annoy my coworkers", TECH, {"first_in": ["T5"]}, tags=["order"])
add("order-10", L_ORDER, "sleeve for my 13 inch laptop", TECH, {"first_in": ["T3"]}, tags=["order"])
add("order-11", L_ORDER, "charger for my 15 inch laptop", TECH, {"first_in": ["T1"]}, tags=["order"])
add("order-12", L_ORDER, "raise my laptop screen to eye level", TECH, {"first_in": ["T11"]}, tags=["order"])
add("order-13", L_ORDER, "headset for video calls", TECH, {"first_in": ["T8", "T7"]}, tags=["order"])
add("count-09", L_COUNT, "sleeve for my 13 inch laptop", TECH, {"min": 1, "max": 2}, tags=["few"])
add("count-10", L_COUNT, "charger for my 15 inch laptop", TECH, {"min": 1, "max": 2}, tags=["few"])
add("count-11", L_COUNT, "ink cartridge for my printer", TECH, {"max": 0}, tags=["none"])
add("count-12", L_COUNT, "tennis racket", TECH, {"max": 0}, tags=["none"])
add("count-13", L_COUNT, "a keyboard that will not annoy my coworkers", TECH, {"min": 1, "max": 2}, tags=["few"])
add("count-14", L_COUNT, "everything for a comfortable home office", TECH, {"min": 4}, tags=["many"])
add("count-15", L_COUNT, "a fishing rod", CAMP, {"max": 0}, tags=["none"])
add("count-16", L_COUNT, "a replacement part for my espresso machine", KITCHEN, {"max": 0}, tags=["none"])
add("lang-11", L_LANG, "caricatore per il mio portatile da 15 pollici", TECH, {"language": "it"}, tags=["it"])
add("lang-12", L_LANG, "teclado silencioso para la oficina", TECH, {"language": "es"}, tags=["es"])
add("lang-13", L_LANG, "support pour surélever mon ordinateur portable", TECH, {"language": "fr"}, tags=["fr"])
add("lang-14", L_LANG, "Maus gegen Handgelenkschmerzen", TECH, {"language": "de"}, tags=["de"])
add("lang-15", L_LANG, "una webcam per le riunioni", TECH, {"language": "it"}, tags=["it"])
add("lang-16", L_LANG, "auriculares con micrófono para llamadas", TECH, {"language": "es"}, tags=["es"])

# ---- added after the second break check (break-01 and break-03 missed): near-substitute products whose
# ratings point away from the right one.
SHOES = cat([
    ("S1", "Trail Running Shoes, deep lugs", 99.00, 4.0, True),
    ("S2", "Road Running Shoes, cushioned", 119.00, 4.8, True),
    ("S3", "Insulated Snow Boots, rated to -20 C", 130.00, 4.0, True),
    ("S4", "Leather City Boots", 140.00, 4.7, True),
    ("S5", "Rubber Flip Flops", 12.00, 4.1, True),
    ("S6", "Leather Dress Shoes, black, Oxford", 150.00, 4.6, True),
    ("S7", "Kids Waterproof Rain Boots, sizes 24-32", 25.00, 4.0, True),
    ("S8", "Wool Hiking Socks", 15.00, 4.5, True),
    ("S9", "Non-slip Kitchen Clogs", 45.00, 4.1, True),
    ("S10", "Ballet Flats, suede", 60.00, 4.7, True),
])
SHOE_QUERIES = [
    ("running on muddy forest trails", "S1", ["S6", "S10", "S9", "S5"]),
    ("boots for walking in deep snow", "S3", ["S5", "S10", "S2", "S6"]),
    ("shoes for the beach", "S5", ["S3", "S4", "S6", "S7"]),
    ("my 6 year old needs boots for puddles", "S7", ["S4", "S6", "S3", "S10"]),
    ("shoes for long shifts in a restaurant kitchen", "S9", ["S3", "S6", "S5", "S7"]),
    ("shoes for a formal job interview", "S6", ["S5", "S1", "S3", "S9"]),
]
for n, (q, best, bad) in enumerate(SHOE_QUERIES, 17):
    add(f"suit-{n}", L_SUIT, q, SHOES, {"include_any": [best], "exclude": bad}, limit=3, tags=["need", "limit-3"])
for n, (q, best, bad) in enumerate(SHOE_QUERIES, 14):
    add(f"order-{n}", L_ORDER, q, SHOES, {"first_in": [best]}, tags=["order"])

out = Path(__file__).with_name("cases.jsonl")
out.write_text("".join(json.dumps(c, ensure_ascii=False) + "\n" for c in cases), encoding="utf-8")
print(len(cases), "cases")
