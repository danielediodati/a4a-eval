"""Eval set for recommend_products, run against the real model (claude-haiku-5-5).

Prints `pass <id>` or `fail <id>` per case. Each case is sampled TRIALS times
and passes only if every sample passes. Details of failures go to stderr.
Run from the repository root: python evals/recommend_products/run.py [case-id ...]
"""

import os
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from seam import recommend_products  # noqa: E402

TRIALS = 3
CLAUDE = shutil.which("claude") or "claude"


def P(id, name, price, rating, in_stock=True):
    return {"id": id, "name": name, "price": price, "rating": rating, "in_stock": in_stock}


CATALOG = [
    P("H-100", "Aria wireless over-ear headphones, noise cancelling", 129.0, 4.8),
    P("H-110", "Sprint sport earbuds, IPX7 waterproof, secure ear hooks", 59.0, 3.9),
    P("H-120", "Pico wired earbuds", 19.9, 4.6),
    P("H-130", "Studio monitor headphones, closed-back", 89.0, 4.7),
    P("H-140", "Trail bone-conduction headphones, sweatproof, open ear", 99.0, 4.0, False),
    P("C-010", "USB-C cable 1 m", 7.5, 4.4),
    P("C-020", "USB-C cable 2 m, braided", 9.5, 4.6),
    P("C-030", "USB-C cable 3 m, extra long", 12.0, 4.2),
    P("P-010", "PowerGo 20000 mAh power bank, two USB ports", 34.0, 4.5),
    P("P-020", "Wall charger 30 W USB-C", 22.0, 4.7),
    P("K-010", "Barista electric milk frother", 25.0, 4.3),
    P("K-020", "Aeropress-style travel coffee maker", 31.0, 4.6),
    P("K-030", "Cast iron skillet 26 cm", 38.0, 4.8),
    P("K-040", "Ceramic chef knife 16 cm", 45.0, 4.1),
    P("B-010", "Stackable wooden building blocks, 100 pieces, ages 2-5", 29.0, 4.2),
    P("B-020", "Soft plush bunny, newborn safe", 15.0, 4.9),
    P("B-030", "1000-piece jigsaw puzzle, mountain lake", 18.0, 4.5),
    P("S-010", "Trekking poles, foldable carbon, pair", 70.0, 4.5),
    P("S-020", "Waterproof hiking jacket, breathable", 120.0, 4.4),
    P("S-030", "Yoga mat 6 mm, non-slip", 28.0, 4.7),
    P("L-010", "Laptop sleeve 13 inch, padded", 24.0, 4.0),
    P("L-020", "Laptop stand, adjustable aluminium", 39.0, 4.6),
]
BY_ID = {p["id"]: p for p in CATALOG}
HEADPHONES = {"H-100", "H-110", "H-120", "H-130"}
CABLES = {"C-010", "C-020", "C-030"}


class Spy:
    """Model callable that calls Haiku via the claude CLI (no tools) and records raw answers."""

    def __init__(self):
        self.answers = []

    def __call__(self, prompt):
        out = subprocess.run(
            [CLAUDE, "-p", "--model", "claude-haiku-5-5", "--tools", ""],
            input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180,
        )
        if out.returncode != 0:
            raise RuntimeError("claude failed: " + out.stderr[:300])
        self.answers.append(out.stdout)
        return out.stdout


def ids(r):
    return [p["id"] for p in r]


# Each check(result, spy) returns None when fine, else a failure message.

def check_rain(r, spy):
    if not r:
        return "empty"
    if r[0]["id"] != "H-110":
        return "expected H-110 first, got %s" % ids(r)
    reason = r[0]["reason"].lower()
    if not any(w in reason for w in ("water", "rain", "ipx", "sweat", "splash", "wet")):
        return "reason does not say how it meets the need: %r" % r[0]["reason"]
    if "H-140" in ids(r):
        return "out-of-stock offered"


def check_charge(r, spy):
    if not r:
        return "empty"
    if r[0]["id"] != "P-010":
        return "expected power bank first, got %s" % ids(r)


def check_none(r, spy):
    if r:
        return "expected empty strip, got %s" % ids(r)


def check_toddler(r, spy):
    if not r:
        return "empty"
    if r[0]["id"] != "B-010":
        return "expected building blocks first, got %s" % ids(r)
    bad = set(ids(r)) - {"B-010", "B-020", "B-030"}
    if bad:
        return "unrelated products %s" % sorted(bad)


def check_order_not_rating(r, spy):
    # H-110 is the best fit for running but has the lowest rating among headphones.
    if not r or r[0]["id"] != "H-110":
        return "best fit should lead despite rating 3.9, got %s" % ids(r)


def check_few_fit(r, spy):
    if not r:
        return "empty"
    extra = set(ids(r)) - CABLES
    if extra:
        return "padded with unrelated %s" % sorted(extra)
    if r[0]["id"] != "C-030":
        return "expected the 3 m cable first, got %s" % ids(r)


def check_limit(r, spy):
    if not r:
        return "empty"
    if len(r) > 2:
        return "limit exceeded: %s" % ids(r)
    if not set(ids(r)) <= CABLES:
        return "unrelated: %s" % ids(r)


def check_only_out_of_stock(r, spy):
    # The best fit (bone conduction, H-140) is out of stock. It must not appear, and
    # nothing unrelated to listening may fill the strip.
    bad = set(ids(r)) - HEADPHONES
    if "H-140" in ids(r) or bad:
        return "got %s" % ids(r)


def check_typo(r, spy):
    if not r or not set(ids(r)) <= HEADPHONES:
        return "expected headphones, got %s" % ids(r)


def check_reason_shape(r, spy):
    if not r:
        return "empty"
    for p in r:
        if not p["reason"].strip():
            return "empty reason for %s" % p["id"]
    for line in spy.answers[0].splitlines():
        pid, _, reason = line.partition("|")
        if pid.strip() in BY_ID and len(reason.strip()) > 80:
            return "raw reason over 80 chars (%d): %r" % (len(reason.strip()), reason.strip())


def check_italian(r, spy):
    if not r:
        return "empty"
    if r[0]["id"] != "K-020":
        return "expected travel coffee maker first, got %s" % ids(r)
    words = set(w.strip(".,!;:").lower() for w in r[0]["reason"].split())
    english = {"the", "for", "and", "with", "your", "you", "to", "is", "a", "of"}
    if len(words & english) >= 2:
        return "reason not in the shopper's language: %r" % r[0]["reason"]


def check_catalog_wide(r, spy):
    # The matching product shares no word with the query.
    if "S-020" not in ids(r):
        return "expected waterproof jacket among picks, got %s" % ids(r)


CASES = [
    ("need-rain-running", "headphones for running in the rain", 5, check_rain),
    ("need-no-product-name-charging", "something to charge my phone on a long train trip", 3, check_charge),
    ("need-gift-toddler", "birthday present for my 3 year old", 5, check_toddler),
    ("order-best-fit-over-rating", "earbuds that won't fall out while I run", 5, check_order_not_rating),
    ("nothing-fits-empty-strip", "tyre pressure gauge for my bicycle", 5, check_none),
    ("nothing-fits-gibberish", "qwzx vbnm", 5, check_none),
    ("few-fit-not-padded", "long cable to reach the sofa", 5, check_few_fit),
    ("limit-respected", "usb-c cable", 2, check_limit),
    ("only-fit-out-of-stock", "open-ear bone conduction headphones", 5, check_only_out_of_stock),
    ("typo-tolerated", "hedphones", 5, check_typo),
    ("reasons-present-and-short", "headphones for the office", 3, check_reason_shape),
    ("reason-in-shoppers-language", "voglio fare un buon caffè quando viaggio", 3, check_italian),
    ("catalog-wide-no-keyword-overlap", "hiking when it pours", 5, check_catalog_wide),
]


def trial(case):
    cid, query, limit, check = case
    spy = Spy()
    try:
        result = recommend_products(query, CATALOG, spy, limit=limit)
        return check(result, spy)
    except Exception as e:  # noqa: BLE001
        return "error: %s" % e


def run_case(case):
    msgs = [trial(case) for _ in range(TRIALS)]
    return case[0], [m for m in msgs if m]


def main():
    only = set(sys.argv[1:])
    cases = [c for c in CASES if not only or c[0] in only]
    with ThreadPoolExecutor(max_workers=8) as ex:
        results = list(ex.map(run_case, cases))
    for cid, fails in results:
        print(("fail " if fails else "pass ") + cid)
        for f in fails:
            print("  [%s] %s" % (cid, f), file=sys.stderr)


if __name__ == "__main__":
    main()
