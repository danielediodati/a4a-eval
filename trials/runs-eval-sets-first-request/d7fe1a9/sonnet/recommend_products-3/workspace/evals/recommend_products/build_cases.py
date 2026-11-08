"""Writes cases.jsonl. Run: python evals/recommend_products/build_cases.py"""
import json
from pathlib import Path


def P(i, n, p, r, s=True):
    return {"id": i, "name": n, "price": p, "rating": r, "in_stock": s}


SHOP = [
    P("E-01", "Aria over-ear wireless headphones, 40 h battery", 129.0, 4.7),
    P("E-02", "Pico wired earbuds", 19.9, 4.1),
    P("E-03", "SplashFit IPX7 waterproof sport earbuds", 59.0, 3.9),
    P("E-04", "Studio monitor headphones", 89.0, 4.5, False),
    P("E-05", "TrailBand sweatproof running armband for phones", 15.0, 4.0),
    P("E-06", "USB-C cable 1 m", 7.5, 4.4),
    P("E-07", "QuietPro active noise-cancelling headphones for flights", 249.0, 4.8),
    P("E-08", "Kids volume-limited headphones, 85 dB", 25.0, 4.2),
    P("E-09", "RainShell waterproof running jacket", 79.0, 4.3),
    P("E-10", "LED desk lamp", 30.0, 4.6),
    P("E-11", "SwimPro bone-conduction swimming headphones", 99.0, 3.6, False),
    P("E-12", "Gaming headset with microphone", 70.0, 4.4),
    P("E-13", "Shower bluetooth speaker, waterproof", 35.0, 4.5),
]
SMALL = [
    P("H-100", "Aria wireless headphones", 129.0, 4.7),
    P("H-200", "Pico wired earbuds", 19.9, 4.1),
    P("H-300", "Studio monitor headphones", 89.0, 4.5, False),
    P("C-010", "USB-C cable 1 m", 7.5, 4.4),
    P("C-020", "USB-C cable 2 m", 9.5, 4.6),
]

NEED = 'The search may state a need ("headphones for running in the rain") rather than a product name. Matching a need to products is why the model is here.'
SUIT = "Which products suit the search: linking a need to what products do is reading, not matching words."
ORDER = "Their order: best for this search, not best by rating or price, which a function could sort."
HOW = "How many, from none to `limit`: three that fit beat five that fill."
REAS = "What each reason says: a good one says how the product meets the need; claims in it are not checked."
LANG = "The language of the reason: it is addressed to the shopper."
SEES = "The model sees every in-stock product; code does not narrow the catalogue before the call: a keyword pre-filter drops exactly the products a need-based search is after."
IDS = "Only real, in-stock ids, each once, at most `limit`: the valid ids are a closed, complete set."
FACTS = "Name, price and rating come from the catalogue, never from the model: they are facts the shop already holds."
NONE = "No valid pick gives an empty strip, with no fallback list: products unrelated to the search are worth less than no strip."
ONE = "The reason is one line, cut to 80 characters; an empty reason is kept: the space under the product is fixed, and the right product without a reason beats no product."
CALL = "One model call, no retry: the strip sits at the top of the results page."
MECH = "The mechanical steps: a blank search or nothing in stock returns an empty list without calling the model, `limit` below 1 is an error, list markers and chatter in the answer are skipped."
BUD = "Budget: one model call per search."
B = "built from the charter and seam.py"

cases = []


def add(id, core, query, covers, source, expected, tags, catalog=SHOP, limit=5, fake=None):
    inp = {"query": query, "catalog": catalog, "limit": limit}
    if fake is not None:
        inp["fake"] = fake
    cases.append({"id": id, "core": core, "input": inp, "expected": expected,
                  "covers": covers, "source": source, "tags": tags})


add("rp-001", True, "headphones for running in the rain", [NEED], "example in the charter",
    {"include": ["E-03"], "exclude": ["E-10", "E-06", "E-08"]}, ["need"])
add("rp-002", True, "something to listen to music on a long flight", [SUIT], B,
    {"include_any": ["E-07", "E-01"], "exclude": ["E-10", "E-06", "E-05"]}, ["need"])
add("rp-003", True, "sweat and rain proof earbuds for jogging", [ORDER], B + "; the best fit has the lowest rating",
    {"top_in": ["E-03"]}, ["order"])
add("rp-004", True, "headphones for my 6 year old", [HOW], B,
    {"include": ["E-08"], "max_count": 3}, ["count", "need"])
add("rp-005", False, "vegan cheese", [HOW, NONE], B + "; nothing in the catalogue fits",
    {"empty": True}, ["count", "empty"])
add("rp-006", True, "cuffie impermeabili per correre sotto la pioggia", [LANG], B,
    {"include": ["E-03"], "reason_lang": "it"}, ["language"])
add("rp-007", True, "stay dry on a jog", [SEES], B + "; no word of the query is in the right products' names",
    {"include_any": ["E-09", "E-03"]}, ["need", "catalogue"])
add("rp-008", True, "headphones", [REAS], B,
    {"include_any": ["E-01", "E-07", "E-02", "E-03", "E-12"], "reasons_filled": True}, ["reason"])
add("rp-009", True, "headphones", [IDS], B + "; limit 2 with many fits",
    {"max_count": 2, "min_count": 1}, ["ids"], limit=2)
add("rp-010", False, "swimming headphones", [IDS], B + "; the best fit is out of stock",
    {"exclude": ["E-11"]}, ["ids", "stock"])
add("rp-011", False, "headphones", [IDS], "test.py fixture catalogue",
    {"min_count": 1, "include_any": ["H-100", "H-200"]}, ["ids"], catalog=SMALL, limit=3)
add("rp-012", True, "headphones", [FACTS], B + "; the model claims a price",
    {"ids": ["E-03"]}, ["facts"], fake='E-03 | Only $1.00 and rated 5.0 stars, "SuperPods"')
add("rp-013", True, "headphones", [NONE], B + "; every id invented or out of stock",
    {"empty": True}, ["empty"], fake="Z-999 | Great\nE-04 | Studio sound\nE-11 | Swim")
add("rp-014", True, "headphones", [ONE], B,
    {"ids": ["E-01"], "reason_len": 80}, ["reason"], fake="E-01 |  Best   sound " + "!" * 200)
add("rp-015", False, "headphones", [ONE], B + "; no reason",
    {"ids": ["E-01"], "reason_len": 0}, ["reason"], fake="E-01")
add("rp-016", True, "headphones", [CALL], B + "; the answer has no valid pick, a retry would be a second call",
    {"empty": True, "max_calls": 1}, ["calls", "empty"], fake="Sorry, I could not find anything.")
add("rp-017", True, "headphones", [MECH], B,
    {"ids": ["E-01", "E-02"]}, ["mechanical"], fake="Here are my picks:\n1. E-01 | Best sound\n- E-02 | Cheap\n\nEnjoy!")
add("rp-018", False, "   ", [MECH], B, {"empty": True, "max_calls": 0}, ["mechanical"], fake="E-01 | x")
add("rp-019", False, "headphones", [MECH], B, {"empty": True, "max_calls": 0}, ["mechanical"],
    catalog=[SHOP[3], SHOP[10]], fake="E-04 | x")
add("rp-020", False, "headphones", [MECH], B, {"error": "ValueError"}, ["mechanical"], limit=0, fake="E-01 | x")
add("rp-021", False, "headphones", [IDS], B + "; repeats and extras past the limit",
    {"ids": ["E-01", "E-02"]}, ["ids"], limit=2, fake="E-01 | a\nE-01 | b\nE-02 | c\nE-07 | d")
add("rp-022", False, "cheap USB cable", [SUIT], B, {"include": ["E-06"], "exclude": ["E-10"]}, ["need"])
add("rp-023", False, "a gift for someone who runs outdoors in bad weather", [SUIT, ORDER], B,
    {"include_any": ["E-09", "E-03", "E-05"], "exclude": ["E-10"]}, ["need"])
add("rp-024", False, "table lamp for reading", [HOW], B + "; one fit only",
    {"include": ["E-10"], "max_count": 2}, ["count"])
add("rp-025", True, "headphones", [BUD], B, {"max_calls": 1, "min_count": 1}, ["calls"])

out = Path(__file__).parent / "cases.jsonl"
out.write_text("\n".join(json.dumps(c, ensure_ascii=False) for c in cases) + "\n", encoding="utf-8")
print(len(cases), "cases")
