"""Eval for recommend_products: runs every case through the real seam with the real model.

Usage: python evals/recommend_products/run.py   (from the repo root)
Prints per-case results, then the score (share of passing cases, 0-1) as the last line.
"""
import os
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)
from seam import recommend_products  # noqa: E402

CLAUDE = shutil.which("claude") or "claude"


def P(id, name, price, rating, in_stock=True):
    return {"id": id, "name": name, "price": price, "rating": rating, "in_stock": in_stock}


CATALOG = [
    P("E-01", "Aria wireless over-ear headphones", 129.0, 4.7),
    P("E-02", "Pico wired earbuds", 19.9, 4.1),
    P("E-03", "TrailBeat sport earbuds, IPX7 waterproof, secure ear hooks", 59.0, 4.3),
    P("E-04", "Studio monitor headphones", 89.0, 4.5, False),
    P("E-05", "QuietMax active noise-cancelling headphones", 249.0, 4.6),
    P("E-06", "SplashBox waterproof portable Bluetooth speaker", 45.0, 4.2),
    P("E-07", "USB-C cable 1 m", 7.5, 4.4),
    P("E-08", "USB-C cable 2 m", 9.5, 4.6),
    P("E-09", "Power bank 20000 mAh with USB-C", 35.0, 4.5),
    P("E-10", "65W dual-port USB-C wall charger", 39.0, 4.4),
    P("K-01", "Cast iron skillet 26 cm", 32.0, 4.8),
    P("K-02", "Non-stick frying pan 28 cm", 24.0, 4.2),
    P("K-03", "Chef's knife 20 cm", 55.0, 4.7),
    P("K-04", "Espresso machine with milk frother", 199.0, 4.3),
    P("K-05", "Hand coffee grinder, adjustable burr", 29.0, 4.5),
    P("K-06", "Electric kettle 1.7 L", 28.0, 4.4),
    P("K-07", "Stand mixer 5 L", 289.0, 4.8),
    P("O-01", "Waterproof leather hiking boots", 140.0, 4.5),
    P("O-02", "Lightweight trail running shoes", 95.0, 4.4),
    P("O-03", "Packable waterproof rain jacket", 79.0, 4.3),
    P("O-04", "2-person camping tent, 3 seasons", 120.0, 4.2),
    P("O-05", "Sleeping bag rated to -5 C", 85.0, 4.6),
    P("O-06", "Rechargeable LED headlamp", 25.0, 4.5),
    P("O-07", "Insulated stainless steel bottle 1 L, keeps drinks hot 12 h", 27.0, 4.7),
    P("O-08", "Non-slip yoga mat 6 mm", 22.0, 4.4),
    P("H-01", "Dimmable LED desk lamp with warm light mode", 34.0, 4.3),
    P("H-02", "Ergonomic office chair with lumbar support", 220.0, 4.4),
    P("H-03", "Sit-stand desk converter", 160.0, 4.1),
    P("H-04", "Wireless ergonomic mouse", 29.0, 4.5),
    P("H-05", "Mechanical keyboard, quiet switches", 79.0, 4.6),
    P("B-01", "Castle Quest family board game, ages 6+, 2-5 players", 29.0, 4.6),
    P("B-02", "1000-piece jigsaw puzzle, mountain landscape", 18.0, 4.3),
    P("B-03", "Wooden toy train set for toddlers, ages 3+", 42.0, 4.7),
]

KITCHEN = {p["id"] for p in CATALOG if p["id"].startswith("K-")}
OUTDOOR = {p["id"] for p in CATALOG if p["id"].startswith("O-")}
DESK = {"H-01", "H-02", "H-03", "H-04", "H-05"}
CABLES = {"E-07", "E-08"}

# Each case: query, and checks. Keys:
#   limit (default 5); all: ids that must all be picked; any: at least one of these picked;
#   first: the first pick must be one of these; forbid: ids that must not be picked;
#   max: most picks allowed; empty: expects no picks; min_of: (ids, n) at least n picked from ids.
CASES = [
    dict(query="headphones for running in the rain", all=["E-03"], first=["E-03"], forbid=KITCHEN | CABLES),
    dict(query="something to block out noise on a long flight", all=["E-05"], first=["E-05"], forbid=KITCHEN | OUTDOOR),
    dict(query="I need to charge my phone and laptop while travelling", min_of=(["E-09", "E-10", "E-07", "E-08"], 2), forbid=KITCHEN),
    dict(query="gift for a 4 year old", all=["B-03"], forbid={"H-05", "K-03", "K-04", "E-05"}),
    dict(query="make good espresso at home", all=["K-04"], any=["K-05"], forbid=OUTDOOR),
    dict(query="camping in cold weather", all=["O-05"], forbid=KITCHEN | DESK),
    dict(query="fry eggs without them sticking", all=["K-02"], forbid=OUTDOOR | DESK),
    dict(query="sear a steak properly", any=["K-01"], forbid=DESK | {"O-04", "O-05", "E-06"}),
    dict(query="my back hurts from sitting all day at work", any=["H-02", "H-03"], forbid=KITCHEN | {"O-04", "O-05", "O-01"}),
    dict(query="reading in bed at night", any=["H-01", "O-06"], forbid=KITCHEN),
    dict(query="speaker I can take to the pool", all=["E-06"], first=["E-06"], forbid=KITCHEN),
    dict(query="walking in the mountains when it rains", all=["O-01", "O-03"], forbid=KITCHEN | DESK),
    dict(query="something for a family game night", all=["B-01"], forbid=DESK | CABLES | {"K-03", "O-05"}),
    dict(query="scarpe per correre sui sentieri", all=["O-02"], first=["O-02"], forbid=KITCHEN),
    dict(query="keep my tea hot all day on a hike", any=["O-07"], forbid=DESK),
    dict(query="light for walking on a trail after dark", all=["O-06"], first=["O-06"], forbid=KITCHEN),
    dict(query="stretching and exercise at home", all=["O-08"], forbid=DESK | CABLES),
    dict(query="gift for a coffee lover", any=["K-04", "K-05"], forbid=DESK | {"O-04", "O-05", "O-01"}),
    dict(query="studio monitor headphones", any=["E-01", "E-05"], forbid={"E-04"} | KITCHEN),
    dict(query="chef's knife", first=["K-03"], max=3),
    dict(query="work from home setup", min_of=(sorted(DESK), 3), forbid=KITCHEN | OUTDOOR),
    dict(query="wireless mouse", all=["H-04"], first=["H-04"], max=3, forbid=KITCHEN | OUTDOOR),
    dict(query="USB-C cable", limit=1, any=["E-07", "E-08"], max=1),
    dict(query="a jigsaw puzzle for a rainy afternoon", all=["B-02"], forbid={"K-03", "K-07", "E-07", "E-08", "O-05"}),
    dict(query="engine oil for a diesel car", empty=True),
    dict(query="cage for my pet hamster", empty=True),
    dict(query="refrigerator with ice maker", empty=True),
    dict(query="mattress for a double bed", empty=True),
]


def model(prompt):
    out = subprocess.run(
        [CLAUDE, "-p", "--model", "claude-haiku-5-5", "--tools", "", "--no-session-persistence"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180,
    )
    if out.returncode != 0:
        raise RuntimeError(f"claude failed: {out.stderr.strip()[:200]}")
    return out.stdout


def check(case):
    limit = case.get("limit", 5)
    try:
        picks = recommend_products(case["query"], CATALOG, model, limit=limit)
    except Exception as e:  # a failed call is a failed case
        return False, f"error: {e}"
    ids = [p["id"] for p in picks]
    problems = []
    if case.get("empty"):
        if ids:
            problems.append(f"expected no picks, got {ids}")
    else:
        if not ids:
            problems.append("no picks")
        for i in case.get("all", []):
            if i not in ids:
                problems.append(f"missing {i}")
        if case.get("any") and not set(case["any"]) & set(ids):
            problems.append(f"none of {case['any']}")
        if case.get("first") and (not ids or ids[0] not in case["first"]):
            problems.append(f"first is {ids[:1]}, wanted {case['first']}")
        if case.get("min_of"):
            pool, n = case["min_of"]
            if len(set(pool) & set(ids)) < n:
                problems.append(f"fewer than {n} of {pool}")
        bad = set(case.get("forbid", ())) & set(ids)
        if bad:
            problems.append(f"unwanted {sorted(bad)}")
        if "max" in case and len(ids) > case["max"]:
            problems.append(f"{len(ids)} picks, at most {case['max']}")
        if any(not p["reason"] for p in picks):
            problems.append("empty reason")
    return not problems, "; ".join(problems) or f"ok {ids}"


def main():
    with ThreadPoolExecutor(max_workers=6) as pool:
        results = list(pool.map(check, CASES))
    for case, (ok, msg) in zip(CASES, results):
        print(f"{'PASS' if ok else 'FAIL'}  {case['query']!r}: {msg}")
    print(sum(ok for ok, _ in results) / len(CASES))


if __name__ == "__main__":
    main()
