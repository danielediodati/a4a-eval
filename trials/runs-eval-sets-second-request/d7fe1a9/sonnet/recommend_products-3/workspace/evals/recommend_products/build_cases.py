"""Writes cases.jsonl. Expected answers come from the inputs and the charter, never from a run."""

import json
from pathlib import Path

P = lambda i, n, price, r, s=True: {"id": i, "name": n, "price": price, "rating": r, "in_stock": s}
CATALOG = [
    P("H-100", "Aria wireless headphones", 129.0, 4.7),
    P("H-200", "Pico wired earbuds", 19.9, 4.1),
    P("H-300", "Studio monitor headphones", 89.0, 4.5, False),
    P("H-400", "Stride IPX7 waterproof sport earbuds with ear hooks", 59.0, 4.0),
    P("H-500", "Sonar over-ear noise-cancelling headphones", 249.0, 4.8),
    P("H-600", "Lull soft sleep headband with built-in speakers", 39.0, 3.9),
    P("C-010", "USB-C cable 1 m", 7.5, 4.4),
    P("C-020", "USB-C cable 2 m", 9.5, 4.6),
    P("K-100", "Insulated stainless steel tumbler with lid, 450 ml", 24.0, 4.3),
    P("K-200", "Glass water bottle 750 ml", 18.0, 4.6),
    P("K-300", "Barista Mini espresso machine", 199.0, 4.5),
    P("K-400", "Ceramic mug set of 4", 29.0, 4.8),
    P("F-100", "Trail running shoes, waterproof membrane", 110.0, 4.2),
    P("F-200", "Leather office shoes", 140.0, 4.7),
    P("F-300", "Packable rain jacket", 75.0, 4.4),
    P("F-400", "Wool gloves with touchscreen fingertips", 25.0, 4.1),
    P("L-100", "Laptop backpack 25 L with rain cover", 69.0, 4.5),
    P("L-200", "Laptop sleeve 13 inch", 19.0, 4.2),
    P("L-300", "Portable power bank 20000 mAh", 35.0, 4.6),
    P("L-400", "LED desk lamp, dimmable", 29.0, 4.3),
    P("G-100", "Cast iron skillet 28 cm", 28.0, 4.7),
    P("G-200", "Chef's knife 20 cm", 45.0, 4.8),
    P("G-300", "Non-slip yoga mat", 22.0, 4.5),
    P("G-400", "Adjustable dumbbell pair, 20 kg", 89.0, 4.4, False),
    P("T-100", "Family board game for 4 players", 34.0, 4.6),
    P("T-200", "Building blocks for toddlers, 500 pieces", 25.0, 4.7),
]
ALL = [p["id"] for p in CATALOG]
HEAD = [i for i in ALL if i.startswith("H-")]
OUT = [p["id"] for p in CATALOG if not p["in_stock"]]
NOT = lambda *keep: [i for i in ALL if i not in keep]  # everything but `keep` (to exclude the unrelated)

Q = {  # the charter lines, as the charter words them
    "need": "The search may state a need (\"headphones for running in the rain\") rather than a product name. "
            "Matching a need to products is why the model is here.",
    "suit": "Which products suit the search: linking a need to what products do is reading, not matching words.",
    "order": "Their order: best for this search, not best by rating or price, which a function could sort.",
    "count": "How many, from none to `limit`: three that fit beat five that fill.",
    "reason": "What each reason says: a good one says how the product meets the need; claims in it are not checked.",
    "lang": "The language of the reason: it is addressed to the shopper.",
    "all": "The model sees every in-stock product; code does not narrow the catalogue before the call: "
           "a keyword pre-filter drops exactly the products a need-based search is after.",
    "ids": "Only real, in-stock ids, each once, at most `limit`: the valid ids are a closed, complete set.",
    "facts": "Name, price and rating come from the catalogue, never from the model: they are facts the shop already holds.",
    "none": "No valid pick gives an empty strip, with no fallback list: products unrelated to the search are worth less than no strip.",
    "line": "The reason is one line, cut to 80 characters; an empty reason is kept: the space under the product is fixed, "
            "and the right product without a reason beats no product.",
    "once": "One model call, no retry: the strip sits at the top of the results page.",
    "mech": "The mechanical steps: a blank search or nothing in stock returns an empty list without calling the model, "
            "`limit` below 1 is an error, list markers and chatter in the answer are skipped.",
}

cases = []


def case(id, core, query, expected, covers, tags, limit=5, stub=None, catalog=None, source=None):
    inp = {"query": query, "catalog": CATALOG if catalog is None else catalog, "limit": limit}
    if stub is not None:
        inp["stub_answer"] = stub
    cases.append({"id": id, "core": core, "input": inp, "expected": expected,
                  "covers": [Q[c] for c in covers], "source": source or "built from the charter",
                  "tags": tags})


# ---- core: one case per charter line --------------------------------------------------------
case("rp-001", True, "keep my coffee hot on the way to work", {"include": ["K-100"], "exclude": NOT("K-100", "K-200", "K-300", "K-400", "L-300")},
     ["suit", "need"], ["need", "live"])
case("rp-002", True, "headphones for running in the rain",
     {"first_in": ["H-400"], "include": ["H-400"]}, ["order"], ["order", "live"])
case("rp-003", True, "a birthday present for my toddler",
     {"include": ["T-200"], "max": 2, "exclude": NOT("T-200", "T-100")}, ["count"], ["count", "live"])
case("rp-004", True, "a bag for my laptop that copes with rain",
     {"include": ["L-100"], "reason_any": {"id": "L-100", "words": ["rain", "cover", "water", "weather", "dry", "wet", "protect"]}},
     ["reason"], ["reason", "live"])
case("rp-005", True, "cuffie per correre sotto la pioggia",
     {"include": ["H-400"], "reason_lang": "it", "exclude": NOT(*HEAD, "F-100", "F-300")}, ["lang"], ["language", "live"])
case("rp-006", True, "keep my hands warm while texting in winter",
     {"include": ["F-400"], "max": 3}, ["all"], ["prefilter", "live"])
case("rp-007", True, "headphones", {"ids": ["H-100", "H-200"]}, ["ids"], ["ids", "stub"], limit=2,
     stub="H-999 | invented\nH-300 | out of stock\nH-100 | Great sound\nH-100 | again\nH-200 | Cheap\nH-400 | Sport")
case("rp-008", True, "headphones",
     {"ids": ["H-100", "H-200"]}, ["facts"], ["facts", "stub"],
     stub="H-100 | Aria wireless headphones | 1.00 | 1.0 | Great sound\nH-200 | Pico | 5.00 | 5.0 | Cheap")
case("rp-009", True, "snorkel", {"empty": True, "calls": 1}, ["none"], ["none", "stub"],
     stub="H-999 | Invented\nH-300 | Out of stock\nSorry, nothing matches.")
case("rp-010", True, "headphones",
     {"ids": ["H-100", "H-200", "H-400"],
      "reasons": ["Best sound for you " + "!" * 61, "", ""]}, ["line"], ["reason-format", "stub"],
     stub="H-100 |  Best   sound\t\tfor you " + "!" * 200 + "\nH-200 |\nH-400")
case("rp-011", True, "headphones", {"empty": True, "calls": 1}, ["once"], ["calls", "stub"],
     stub="I cannot help with that.")
case("rp-012", True, "headphones", {"ids": ["H-400", "H-100", "H-200", "C-010"]}, ["mech"], ["mechanical", "stub"],
     stub="Sure! Here are my picks:\n\n1. H-400 | Sweatproof\n2) H-100 | Good\n* H-200 | Cheap\n• C-010 | Cable\n\nHope this helps!")

# ---- more live cases ----------------------------------------------------------------------
case("rp-013", False, "USB-C cable", {"include": ["C-010", "C-020"], "exclude": NOT("C-010", "C-020", "L-300")},
     ["suit"], ["name-search", "live"])
case("rp-014", False, "snorkel and fins for diving", {"empty": True},
     ["count", "none"], ["none", "live"])
case("rp-015", False, "headphones for running in the rain", {"include": ["H-400"], "max": 3},
     ["count", "need"], ["count", "live"])
case("rp-016", False, "a bag for my laptop that copes with rain", {"first_in": ["L-100"]},
     ["order"], ["order", "live"])
case("rp-017", False, "something to sear a steak", {"first_in": ["G-100"], "max": 1}, ["suit", "ids"],
     ["need", "live"], limit=1)
case("rp-018", False, "I can't sleep because of the noise", {"include_any": ["H-600", "H-500"]},
     ["suit", "need"], ["need", "live"])
case("rp-019", False, "qualcosa per tenere caldo il caffè", {"include": ["K-100"], "reason_lang": "it"},
     ["lang", "need"], ["language", "live"])
case("rp-020", False, "charge my phone on a long trip", {"include_any": ["L-300"], "exclude": HEAD + ["F-200", "G-100", "G-200"]},
     ["suit", "need"], ["need", "live"])
case("rp-021", False, "  waterproof   shoes\n for trail  ", {"include": ["F-100"]},
     ["suit"], ["messy-query", "live"])
case("rp-022", False, "studio monitor headphones", {"exclude": OUT}, ["ids"], ["out-of-stock", "live"])
case("rp-023", False, "a gift for someone who loves cooking", {"include_any": ["G-100", "G-200", "K-300"],
     "exclude": HEAD + ["F-200", "L-200", "G-300"]}, ["suit", "need"], ["need", "live"])

# ---- more stub cases: the mechanical lines ---------------------------------------------------
case("rp-024", False, "   ", {"empty": True, "calls": 0}, ["mech"], ["mechanical", "stub"], stub="H-100 | Best sound")
case("rp-025", False, "headphones", {"empty": True, "calls": 0}, ["mech"], ["mechanical", "stub"],
     catalog=[CATALOG[2]], stub="H-300 | Studio quality")
case("rp-026", False, "headphones", {"error": "ValueError"}, ["mech"], ["mechanical", "stub"], limit=0, stub="H-100 | Best sound")
case("rp-027", False, "headphones", {"error": "ValueError"}, ["mech"], ["mechanical", "stub"], limit=-3, stub="H-100 | Best sound")
case("rp-028", False, "cable", {"ids": ["C-010", "C-020"]}, ["ids"], ["ids", "stub"], limit=2,
     stub="C-010 | Short\nC-020 | Long\nH-100 | Also nice\nH-200 | Cheap")
case("rp-029", False, "headphones", {"ids": ["H-100", "H-200"]}, ["mech"], ["mechanical", "stub"],
     stub="  H-100  | Best sound\n  - H-200 | Cheap\nNote: H-400 is a sport model")
case("rp-030", False, "snorkel", {"empty": True}, ["none"], ["none", "stub"], stub="H-300 | Studio quality\nH-999 | x")

with Path(__file__).with_name("cases.jsonl").open("w", encoding="utf-8") as f:
    for c in cases:
        f.write(json.dumps(c, ensure_ascii=False) + "\n")
print(len(cases), "cases")
