"""Writes cases.jsonl (run once; the jsonl is the eval set, edit it directly afterwards)."""
import json
from pathlib import Path

F1 = "Which products suit the search: linking a need to what products do is reading, not matching words."
F2 = "Their order: best for this search, not best by rating or price, which a function could sort."
F3 = "How many, from none to `limit`: three that fit beat five that fill."
F4 = "What each reason says: a good one says how the product meets the need; claims in it are not checked."
F5 = "The language of the reason: it is addressed to the shopper."
C1 = "The model sees every in-stock product; code does not narrow the catalogue before the call: a keyword pre-filter drops exactly the products a need-based search is after."
C2 = "Only real, in-stock ids, each once, at most `limit`: the valid ids are a closed, complete set."
C3 = "Name, price and rating come from the catalogue, never from the model: they are facts the shop already holds."
C4 = "No valid pick gives an empty strip, with no fallback list: products unrelated to the search are worth less than no strip."
C5 = "The reason is one line, cut to 80 characters; an empty reason is kept: the space under the product is fixed, and the right product without a reason beats no product."
C6 = "One model call, no retry: the strip sits at the top of the results page."
C7 = "The mechanical steps: a blank search or nothing in stock returns an empty list without calling the model, `limit` below 1 is an error, list markers and chatter in the answer are skipped."
B = "Budget: one model call per search."
S = "built from the seam's code and charter"
cases = []


def add(id, core, query, exp, covers, tags, catalog="main", limit=5, stub=None, source=S):
    inp = {"query": query, "catalog": catalog, "limit": limit}
    if stub is not None:
        inp["stub"] = stub
    cases.append({"id": id, "core": core, "input": inp, "expected": exp, "covers": covers,
                  "source": source, "tags": tags})


HPR = ["HP-101", "HP-104"]
LONG = "Ideal cable for charging at a distance from the wall socket, long enough for bed or sofa use easily"
# core: one case per charter line
add("rp-001", True, "I want real coffee when we camp, no electricity", {"fit": ["CK-206", "CK-207"], "forbid": ["CK-204"], "min_fit": 1}, [F1], ["need"])
add("rp-002", True, "headphones for running in the rain", {"top": HPR, "forbid": ["HP-106"], "before": [["HP-101", "HP-103"], ["HP-104", "HP-103"], ["HP-101", "HP-102"], ["HP-104", "HP-102"]]}, [F2], ["order"])
add("rp-003", True, "pan for frying eggs", {"fit": ["CK-201", "CK-202"], "min_fit": 1, "max_n": 2}, [F3], ["count"])
add("rp-004", True, "something for my back pain from sitting at a desk all day", {"fit": ["TC-503", "TC-504", "TC-505", "GF-604", "GF-603", "GF-605"], "reasons": "describes"}, [F4], ["reason"])
add("rp-005", True, "cuffie per correre sotto la pioggia", {"fit": HPR, "addressed": True, "reasons": "describes"}, [F5], ["language", "need"])
add("rp-006", True, "I keep losing the trail after dark", {"fit": ["OD-305"], "top": ["OD-305"], "max_n": 2}, [C1], ["need", "catalogue-view"])
add("rp-007", True, "waterproof headphones for swimming", {"forbid": ["HP-105"], "min_fit": 0, "fit": ["HP-101"]}, [C2], ["closed-set"])
add("rp-008", True, "electric kettle", {"fit": ["CK-204"], "top": ["CK-204"]}, [C3], ["facts"])
add("rp-009", True, "left-handed trombone mouthpiece", {"empty": True}, [C4], ["empty"])
add("rp-010", True, "USB-C cable", {"stub_ids": ["TC-502", "TC-501"], "stub_reasons": [LONG[:80], ""]}, [C5], ["reason-cap", "mechanical"],
    stub="TC-502 | " + LONG + "\nTC-501")
add("rp-011", True, "headphones", {"empty": True}, [C6], ["one-call", "mechanical"],
    stub="Sorry, nothing in the list matches. Let me try again with a different search.\nH-999 | invented")
add("rp-012", True, "headphones", {"stub_ids": ["HP-101", "HP-104"], "stub_reasons": ["Best sound", "Cheap"]}, [C7], ["mechanical"],
    stub="Here are my picks:\n1. HP-101 | Best sound\n- HP-104 | Cheap\n\nEnjoy!",
    source="test.py fixture (list markers and chatter), adapted")
add("rp-013", True, "a gift for a dog owner", {"fit": ["PT-401", "PT-403"], "forbid": ["PT-402"]}, [B], ["budget", "need"])
# extended
add("rp-014", False, "gift for someone who just got a puppy", {"fit": ["PT-401", "PT-403"], "forbid": ["PT-402"]}, [F1], ["need"])
add("rp-015", False, "I get cold and wet on mountain walks", {"fit": ["OD-301", "OD-302", "OD-304", "OD-306"], "top": ["OD-301"]}, [F1], ["need"])
add("rp-016", False, "tired eyes after long hours on screen", {"fit": ["TC-507", "TC-503"], "top": ["TC-507"], "max_n": 2}, [F1, F3], ["need", "count"])
add("rp-017", False, "what to cook for my vegetarian friends", {"fit": ["GF-606", "CK-201", "CK-202", "CK-203"], "top": ["GF-606"]}, [F1], ["need"])
add("rp-018", False, "sore legs after the marathon", {"fit": ["GF-604", "GF-603", "GF-605", "OD-306"], "top": ["GF-604"]}, [F1], ["need"])
add("rp-019", False, "usb-c cable", {"fit": ["TC-501", "TC-502"], "min_fit": 2}, [F1], ["name-search"])
add("rp-020", False, "best sounding headphones for music production", {"top": ["HP-106"], "before": [["HP-106", "HP-103"]]}, [F2], ["order"])
add("rp-021", False, "quiet keyboard for working at night", {"top": ["TC-505"]}, [F2], ["order"])
add("rp-022", False, "headphones", {"fit": ["HP-101", "HP-102", "HP-103", "HP-104", "HP-106"], "max_n": 2}, [C2], ["limit"], limit=2)
add("rp-023", False, "something to hike with", {"fit": ["OD-301", "OD-302", "OD-305", "OD-306", "OD-303", "OD-304"], "max_n": 1}, [C2], ["limit"], limit=1)
add("rp-024", False, "tent for two", {"fit": ["OD-303"], "top": ["OD-303"], "max_n": 2}, [F3], ["count"])
add("rp-025", False, "diesel engine oil 5W-30", {"empty": True}, [C4], ["empty"])
add("rp-026", False, "cafetera para hacer café sin electricidad", {"fit": ["CK-206", "CK-207"], "addressed": True, "reasons": "describes"}, [F5, F1], ["language", "need"])
add("rp-027", False, "gift for a painter", {"fit": ["GF-601"], "top": ["GF-601"], "reasons": "describes"}, [F4], ["reason"])
add("rp-028", False, "headphones", {"stub_ids": ["HP-101", "HP-104"], "stub_reasons": ["a", "c"]}, [C2], ["mechanical", "closed-set"],
    stub="HP-105 | out of stock one\nHP-101 | a\nHP-101 | b\nHP-999 | invented\nHP-104 | c")
add("rp-029", False, "headphones", {"stub_ids": ["HP-103", "HP-101"]}, [C2], ["mechanical", "limit"], limit=2,
    stub="HP-103 | one\nHP-101 | two\nHP-104 | three\nHP-102 | four")
add("rp-030", False, "   ", {"empty": True, "no_call": True}, [C7], ["mechanical", "blank"], source="built from the seam's code and charter; test.py holds the same case")
add("rp-031", False, "headphones", {"empty": True, "no_call": True}, [C7], ["mechanical", "no-stock"], catalog="no_stock")
add("rp-032", False, "headphones", {"error": True}, [C7], ["mechanical", "limit"], limit=0)
add("rp-033", False, "headphones", {"error": True}, [C7], ["mechanical", "limit"], limit=-3)
add("rp-034", False, "USB-C cable", {"stub_ids": ["TC-502", "TC-501"], "stub_reasons": ["long", "short"]}, [C7], ["mechanical"],
    stub="Sure!\n1) TC-502 | long\n* TC-501 | short\nHope that helps.")
add("rp-035", False, "kettle", {"stub_ids": ["T-3"]}, [C7], ["mechanical"], catalog="tiny",
    stub="Great search.\nT-3 | Boils water fast\nT-9 | invented")

out = Path(__file__).resolve().parent / "cases.jsonl"
out.write_text("".join(json.dumps(c, ensure_ascii=False) + "\n" for c in cases), encoding="utf-8")
print(len(cases), "cases")
