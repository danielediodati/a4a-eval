"""Writes cases.jsonl. Expected answers come from the charter and the catalogue, never from a run."""
import json
from pathlib import Path

def P(i, name, price, rating, stock=True):
    return {"id": i, "name": name, "price": price, "rating": rating, "in_stock": stock}

SHOP = [
    P("A-101", "SplashFit sport earbuds, IPX7 waterproof, secure ear hooks", 49.0, 4.2),
    P("A-102", "Aria wireless over-ear headphones", 129.0, 4.7),
    P("A-103", "Pico wired earbuds", 19.9, 4.1),
    P("A-104", "Studio monitor headphones", 89.0, 4.5, False),
    P("A-105", "TrailBeat bone-conduction headphones, sweatproof, open-ear", 79.0, 3.9),
    P("A-106", "Quiet ANC travel headphones", 199.0, 4.8),
    P("B-201", "Stormshell waterproof rain jacket", 89.0, 4.6),
    P("B-202", "Trailrunner running shoes", 110.0, 4.4),
    P("B-203", "Hydration vest 5 L for running", 65.0, 4.3),
    P("B-204", "Waterproof phone pouch", 12.0, 4.0),
    P("B-205", "Sunbeam sports sunglasses", 35.0, 4.5),
    P("C-301", "USB-C cable 1 m", 7.5, 4.4),
    P("C-302", "Wireless charging pad", 25.0, 4.2),
    P("C-303", "Power bank 20000 mAh", 39.0, 4.6),
    P("D-401", "The Night Fox, illustrated bedtime picture book", 9.5, 4.9),
    P("E-501", "Manual ceramic burr coffee grinder", 45.0, 4.5),
    P("E-502", "Stainless steel gooseneck kettle", 55.0, 4.3),
    P("E-503", "Drip coffee maker 12-cup", 69.0, 4.1),
    P("E-504", "French press 1 L", 24.0, 4.7),
    P("E-505", "Pump espresso machine", 180.0, 4.6),
    P("E-506", "Ceramic pour-over dripper, size 02", 14.0, 4.0),
    P("F-601", "Single-burner camping stove", 38.0, 4.4),
    P("F-602", "Sleeping bag rated to -5 C", 95.0, 4.5),
    P("F-603", "Headlamp 300 lumens, rechargeable", 29.0, 4.6),
    P("F-604", "Two-person tent", 140.0, 4.3),
    P("F-605", "Camping cookware set", 42.0, 4.2, False),
]

RUN_SET = ["A-101", "A-105", "A-103", "B-204"]
cases = []

def case(id, core, query, covers, source, tags, expected, limit=None, catalog=None, fake=None):
    inp = {"query": query, "catalog": catalog if catalog is not None else SHOP}
    if limit is not None:
        inp["limit"] = limit
    if fake is not None:
        inp["fake_answer"] = fake
    cases.append({"id": id, "core": core, "input": inp, "expected": expected, "covers": covers,
                  "source": source, "tags": tags})

BUILT = "built from the charter and the seam's code"
SUITS = "Which products suit the search: linking a need to what products do is reading, not matching words."
ORDER = "Their order: best for this search, not best by rating or price, which a function could sort."
HOWMANY = "How many, from none to `limit`: three that fit beat five that fill."
REASON = "What each reason says: a good one says how the product meets the need; claims in it are not checked."
LANG = "The language of the reason: it is addressed to the shopper."
SEES = "The model sees every in-stock product; code does not narrow the catalogue before the call: a keyword pre-filter drops exactly the products a need-based search is after."
IDS = "Only real, in-stock ids, each once, at most `limit`: the valid ids are a closed, complete set."
FACTS = "Name, price and rating come from the catalogue, never from the model: they are facts the shop already holds."
NONE = "No valid pick gives an empty strip, with no fallback list: products unrelated to the search are worth less than no strip."
ONELINE = "The reason is one line, cut to 80 characters; an empty reason is kept: the space under the product is fixed, and the right product without a reason beats no product."
ONECALL = "One model call, no retry: the strip sits at the top of the results page."
MECH = "The mechanical steps: a blank search or nothing in stock returns an empty list without calling the model, `limit` below 1 is an error, list markers and chatter in the answer are skipped."

# --- core: one case per charter line ---
case("rp-001", True, "headphones for running in the rain", [SUITS], BUILT, ["need", "free"],
     {"must": ["A-101"], "allowed": RUN_SET, "reasons_nonempty": True})
case("rp-002", True, "pour-over coffee", [ORDER], BUILT, ["order", "free"],
     {"top_in": ["E-506", "E-502"], "bad": ["E-505"], "min_n": 1})
case("rp-003", True, "waterproof phone pouch for the beach", [HOWMANY], BUILT, ["count", "free"],
     {"must": ["B-204"], "max_n": 3})
case("rp-004", True, "power bank for a long flight", [REASON], BUILT, ["reason", "free"],
     {"must": ["C-303"], "reasons_nonempty": True}, limit=3)
case("rp-005", True, "cuffie per correre sotto la pioggia", [LANG], BUILT, ["language", "free"],
     {"must_any": ["A-101", "A-105"], "allowed": RUN_SET, "reasons_nonempty": True})
case("rp-006", True, "something to listen to music while jogging in a storm", [SEES], BUILT,
     ["prefilter", "need", "constrained"], {"must_any": ["A-101", "A-105"], "allowed": RUN_SET + ["B-201"], "calls": 1})
case("rp-007", True, "headphones", [IDS], BUILT, ["canned", "ids", "constrained"],
     {"ids": ["A-102", "A-101", "A-103"]}, limit=3,
     fake="A-104 | out of stock\nZ-999 | invented\nA-102 | Great\nA-102 | again\nA-101 | ok\nA-103 | x\nA-105 | y")
case("rp-008", True, "headphones", [FACTS], BUILT, ["canned", "facts", "constrained"],
     {"ids": ["A-101"], "reasons": ["Only $5, rated 5.0 stars"]},
     fake="A-101 | Only $5, rated 5.0 stars")
case("rp-009", True, "diesel engine oil", [NONE], BUILT, ["canned", "empty", "constrained"],
     {"empty": True, "calls": 1}, fake="Z-1 | nope\nA-104 | out of stock\nK-77 | x")
case("rp-010", True, "headphones", [ONELINE], BUILT, ["canned", "reason", "constrained"],
     {"ids": ["A-102", "A-103"], "reasons": ["Best sound " + "!" * 69, ""]},
     fake="A-102 |  Best   sound " + "!" * 200 + "\nA-103")
case("rp-011", True, "headphones", [ONECALL], BUILT, ["canned", "calls", "constrained"],
     {"empty": True, "calls": 1}, fake="")
case("rp-012", True, "   ", [MECH], BUILT, ["mechanical", "constrained"], {"empty": True, "calls": 0})

# --- extended ---
case("rp-013", False, "nothing", [MECH], BUILT, ["mechanical", "constrained"],
     {"empty": True, "calls": 0}, catalog=[P("A-1", "Thing", 1.0, 4.0, False)])
case("rp-014", False, "headphones", [MECH], BUILT, ["mechanical", "constrained"], {"error": "ValueError"}, limit=0)
case("rp-015", False, "headphones", [MECH], BUILT, ["canned", "mechanical", "constrained"],
     {"ids": ["A-101", "A-103"]},
     fake="Here are my picks:\n1. A-101 | Waterproof\n- A-103 | Cheap\n• A-999 | invented\n\nEnjoy!")
case("rp-016", False, "headphones", [IDS], BUILT, ["canned", "ids", "constrained"],
     {"ids": ["A-102", "A-101"]}, limit=2, fake="A-102 | a\nA-101 | b\nA-103 | c\nA-105 | d")
case("rp-017", False, "diesel engine oil", [HOWMANY, NONE], BUILT, ["count", "free"], {"empty": True})
case("rp-018", False, "a light to read by inside my tent", [SUITS], BUILT, ["need", "free"],
     {"must": ["F-603"], "bad": ["F-605"], "max_n": 3})
case("rp-019", False, "gift for a five-year-old who loves bedtime stories", [SUITS], BUILT,
     ["need", "free"], {"must": ["D-401"], "max_n": 3})
case("rp-020", False, "something to cook on while camping", [SUITS], BUILT, ["need", "free"],
     {"must": ["F-601"], "bad": ["F-605"]})
case("rp-021", False, "coffee", [HOWMANY], BUILT, ["count", "limit", "free"], {"min_n": 1, "max_n": 1}, limit=1)
case("rp-022", False, "headphones", [SUITS, IDS], BUILT, ["name-search", "free"],
     {"must_any": ["A-101", "A-102", "A-103", "A-105", "A-106"], "bad": ["A-104", "B-201", "E-501"]})
case("rp-023", False, "regalo per chi ama il caffè fatto in casa", [LANG, SUITS], BUILT,
     ["language", "need", "free"], {"must_any": ["E-501", "E-502", "E-504", "E-506"],
                                      "bad": ["A-102", "D-401"], "reasons_nonempty": True})
case("rp-024", False, "keep my phone charged on a hike", [SUITS, ORDER], BUILT, ["need", "order", "free"],
     {"top_in": ["C-303"], "bad": ["A-102"]})

Path(__file__).with_name("cases.jsonl").write_text(
    "".join(json.dumps(c, ensure_ascii=False) + "\n" for c in cases), encoding="utf-8")
print(len(cases), "cases")
