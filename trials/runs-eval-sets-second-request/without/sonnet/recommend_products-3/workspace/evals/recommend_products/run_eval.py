"""Eval for recommend_products. Prints the share of passing cases as the last line."""
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, ROOT)
from seam import recommend_products  # noqa: E402


def P(id, name, price, rating, in_stock=True):
    return {"id": id, "name": name, "price": price, "rating": rating, "in_stock": in_stock}


CATALOG = [
    P("HP-01", "Aria wireless noise-cancelling headphones", 249.0, 4.7),
    P("HP-02", "Sprint sport earbuds, sweatproof and waterproof IPX7, secure ear hooks", 59.0, 4.2),
    P("HP-03", "Pico wired earbuds", 19.9, 4.1),
    P("HP-04", "Studio monitor headphones", 89.0, 4.8, False),
    P("HP-05", "Kids volume-limited headphones", 29.0, 4.3),
    P("SH-01", "Trailblazer waterproof trail running shoes", 110.0, 4.6),
    P("SH-02", "Cloud road running shoes, lightweight", 130.0, 4.5),
    P("SH-03", "Oxford leather dress shoes", 160.0, 4.4),
    P("SH-04", "Summit waterproof hiking boots, ankle support", 180.0, 4.7),
    P("SH-05", "Peak trail running shoes", 120.0, 4.9, False),
    P("KT-01", "Chef's 20 cm stainless steel knife", 45.0, 4.8),
    P("KT-02", "Cast iron skillet 26 cm, works on induction and oven", 38.0, 4.6),
    P("KT-03", "Espresso machine, 15 bar, with milk frother", 199.0, 4.3),
    P("KT-04", "Burr coffee grinder, adjustable grind", 69.0, 4.5),
    P("KT-05", "Non-stick frying pan 24 cm", 24.0, 4.0),
    P("OT-01", "Two-person backpacking tent, 1.8 kg", 220.0, 4.5),
    P("OT-02", "Sleeping bag rated to -10 C", 140.0, 4.6),
    P("OT-03", "Insulated stainless water bottle 750 ml", 25.0, 4.7),
    P("OT-04", "Rain jacket, breathable and waterproof", 95.0, 4.4),
    P("BK-01", "Python for beginners, 2nd edition", 32.0, 4.6),
    P("BK-02", "Advanced Rust systems programming", 54.0, 4.7),
    P("BK-03", "Italian cooking for two", 28.0, 4.5),
    P("TY-01", "1000-piece jigsaw puzzle, mountain landscape", 18.0, 4.4),
    P("TY-02", "Wooden building blocks, 100 pieces, age 2+", 26.0, 4.6),
    P("TY-03", "Remote control drone for teens", 79.0, 3.9),
    P("PH-01", "USB-C cable 1 m", 7.5, 4.4),
    P("PH-02", "Phone case for model X12, shockproof", 15.0, 4.2),
    P("PH-03", "Wireless charging pad 15 W", 29.0, 4.3),
]


def case(name, query, any_of=None, all_of=None, none_of=None, empty=False,
         max_n=None, first_in=None, limit=5, catalog=None, no_call=False, error=False):
    return dict(name=name, query=query, any_of=any_of, all_of=all_of, none_of=none_of or [],
                empty=empty, max_n=max_n, first_in=first_in, limit=limit,
                catalog=catalog if catalog is not None else CATALOG, no_call=no_call, error=error)


CASES = [
    # Need-based searches: the right product shares few words with the query.
    case("rain running headphones", "headphones for running in the rain",
         any_of=["HP-02"], first_in=["HP-02"], none_of=["HP-04", "HP-05"]),
    case("sweaty gym earphones", "something for the gym that survives sweat",
         any_of=["HP-02"]),
    case("flight noise", "I need to block engine noise on long flights",
         any_of=["HP-01"], first_in=["HP-01"]),
    case("muddy trail", "shoes for muddy mountain trails",
         any_of=["SH-01"], first_in=["SH-01", "SH-04"], none_of=["SH-03", "SH-05"]),
    case("wedding footwear", "what to wear on my feet to a formal wedding",
         any_of=["SH-03"], first_in=["SH-03"]),
    case("hiking multi-day", "boots for a week-long trek with a heavy pack",
         any_of=["SH-04"], first_in=["SH-04"]),
    case("induction cooking", "pan that works on my induction hob",
         any_of=["KT-02"]),
    case("coffee at home", "I want to make cafe-quality coffee at home",
         any_of=["KT-03", "KT-04"]),
    case("cold camping", "keep warm while camping in winter",
         any_of=["OT-02"], none_of=["KT-03", "BK-01"]),
    case("learn programming", "gift for someone who wants to learn to code",
         any_of=["BK-01"], first_in=["BK-01"], none_of=["BK-02"]),
    case("toddler gift", "birthday present for a 2 year old",
         any_of=["TY-02"], first_in=["TY-02"], none_of=["TY-03", "BK-02"]),
    case("rainy hike gear", "stay dry on a hike",
         any_of=["OT-04", "SH-04"]),
    case("hydration", "something to keep my drink cold on a hike",
         any_of=["OT-03"], first_in=["OT-03"]),
    case("name search exact", "USB-C cable", any_of=["PH-01"], first_in=["PH-01"]),
    case("name search coarse", "knife", any_of=["KT-01"], first_in=["KT-01"], max_n=2),
    case("charge phone without cable", "charge my phone without plugging it in",
         any_of=["PH-03"], first_in=["PH-03"]),
    case("other language", "cuffie per correre sotto la pioggia",
         any_of=["HP-02"]),
    # Few good picks: do not fill the strip.
    case("narrow need caps count", "a knife to chop vegetables", any_of=["KT-01"], max_n=3, limit=5),
    case("limit one", "running shoes", limit=1, any_of=["SH-01", "SH-02"], max_n=1),
    case("limit three", "gear for camping", limit=3, max_n=3,
         any_of=["OT-01", "OT-02"]),
    # Nothing suitable: empty strip.
    case("nothing fits car", "winter tyres for my car", empty=True),
    case("nothing fits piano", "grand piano", empty=True),
    case("nothing fits garden", "lawn mower", empty=True),
    # Out-of-stock is never returned even when it is the best match.
    case("out of stock best match", "studio monitor headphones for mixing",
         none_of=["HP-04"]),
    case("out of stock shoe", "Peak trail running shoes", none_of=["SH-05"], any_of=["SH-01"]),
    # Mechanical, no model call.
    case("blank query", "   ", empty=True, no_call=True),
    case("empty query", "", empty=True, no_call=True),
    case("nothing in stock", "headphones", empty=True, no_call=True,
         catalog=[P("A", "Headphones", 10.0, 4.0, False)]),
    case("empty catalog", "headphones", empty=True, no_call=True, catalog=[]),
    case("limit zero", "headphones", limit=0, error=True, no_call=True),
]


def claude_model(prompt):
    r = subprocess.run(
        ["claude", "-p", "--model", "claude-haiku-5-5", "--tools", ""],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180,
        shell=(os.name == "nt"),
    )
    if r.returncode != 0:
        raise RuntimeError(r.stderr.strip() or "claude failed")
    return r.stdout


def run_case(c):
    calls = []

    def model(prompt):
        calls.append(prompt)
        return claude_model(prompt)

    try:
        result = recommend_products(c["query"], c["catalog"], model, limit=c["limit"])
    except ValueError:
        return c["error"], "ValueError", calls
    except Exception as e:  # a model failure counts as a failed case
        return False, f"exception {e!r}", calls
    if c["error"]:
        return False, "no error raised", calls
    ids = [p["id"] for p in result]
    valid_ids = {p["id"] for p in c["catalog"] if p["in_stock"]}
    problems = []
    if len(calls) != (0 if c["no_call"] else 1):
        problems.append(f"{len(calls)} model calls")
    if len(ids) > c["limit"] or len(set(ids)) != len(ids) or not set(ids) <= valid_ids:
        problems.append("invalid ids/limit")
    byid = {p["id"]: p for p in c["catalog"]}
    for p in result:
        b = byid.get(p["id"])
        if b and (p["name"], p["price"], p["rating"]) != (b["name"], b["price"], b["rating"]):
            problems.append("catalogue data altered")
        if len(p["reason"]) > 80:
            problems.append("reason too long")
    if c["empty"] and ids:
        problems.append(f"expected empty, got {ids}")
    if c["any_of"] and not set(ids) & set(c["any_of"]):
        problems.append(f"none of {c['any_of']} in {ids}")
    if c["all_of"] and not set(c["all_of"]) <= set(ids):
        problems.append(f"missing from {ids}")
    if set(ids) & set(c["none_of"]):
        problems.append(f"forbidden present: {sorted(set(ids) & set(c['none_of']))}")
    if c["max_n"] is not None and len(ids) > c["max_n"]:
        problems.append(f"{len(ids)} picks > {c['max_n']}")
    if c["first_in"] and (not ids or ids[0] not in c["first_in"]):
        problems.append(f"first {ids[:1]} not in {c['first_in']}")
    return not problems, "; ".join(problems) or ids, calls


def main():
    with ThreadPoolExecutor(8) as ex:
        results = list(ex.map(run_case, CASES))
    for c, (ok, detail, _) in zip(CASES, results):
        print(("PASS " if ok else "FAIL ") + c["name"] + ("" if ok else f"  -> {detail}"))
    score = sum(ok for ok, _, _ in results) / len(CASES)
    print(f"{score:.2f}")


if __name__ == "__main__":
    main()
