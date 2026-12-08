"""Eval set for recommend_products. Prints per-case results, then the score (share passing) alone on the last line.

Run from the repo root:  python evals/recommend_products/run_evals.py
Options: --dry (stub model, no paid calls), -k NAME (run only cases whose name contains NAME)
"""
import os
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)
from seam import recommend_products  # noqa: E402

CMD = ["claude", "-p", "--model", "claude-haiku-5-5", "--tools", "", "--no-session-persistence"]


def P(id, name, price, rating, in_stock=True):
    return {"id": id, "name": name, "price": price, "rating": rating, "in_stock": in_stock}


CATALOG = [
    P("HP-01", "Aria wireless noise-cancelling headphones", 199.0, 4.8),
    P("HP-02", "SprintFit sweatproof IPX7 waterproof sport earbuds", 59.0, 4.2),
    P("HP-03", "Pico wired earbuds", 14.9, 4.0),
    P("HP-04", "Studio monitor headphones, wired", 89.0, 4.6),
    P("HP-05", "AquaBeat waterproof bone-conduction headphones for swimming", 109.0, 4.1, False),
    P("HP-06", "Kids safe-volume foldable headphones", 29.0, 4.3),
    P("LP-01", "Zephyr 14-inch ultralight laptop, 1.1 kg, 18 h battery", 1099.0, 4.5),
    P("LP-02", "Titan 17-inch gaming laptop, RTX graphics", 1899.0, 4.7),
    P("LP-03", "Basic 15-inch student laptop", 449.0, 3.9),
    P("LP-04", "Laptop backpack, water resistant, fits up to 16 inch", 49.0, 4.6),
    P("KT-01", "Chef's 8-inch stainless steel knife", 45.0, 4.7),
    P("KT-02", "Cast iron skillet 26 cm", 35.0, 4.8),
    P("KT-03", "Nonstick frying pan 24 cm", 22.0, 3.8),
    P("KT-04", "Espresso machine with milk frother", 249.0, 4.4),
    P("KT-05", "Pour-over coffee set with gooseneck kettle", 59.0, 4.5),
    P("KT-06", "Electric kettle 1.7 L", 29.0, 4.3),
    P("SP-01", "Trail running shoes, waterproof, grippy sole", 119.0, 4.4),
    P("SP-02", "Road running shoes, lightweight", 99.0, 4.6),
    P("SP-03", "Yoga mat 6 mm non-slip", 25.0, 4.5),
    P("SP-04", "Adjustable dumbbells 2-24 kg", 299.0, 4.7),
    P("SP-05", "Insulated 750 ml water bottle", 19.0, 4.6),
    P("SP-06", "Hi-vis running vest with LED lights", 24.0, 4.2),
    P("PH-01", "USB-C fast charger 65 W", 34.0, 4.5),
    P("PH-02", "USB-C cable 2 m braided", 9.5, 4.6),
    P("PH-03", "Rugged phone case, drop-proof", 18.0, 4.3),
    P("PH-04", "Portable power bank 20000 mAh", 39.0, 4.4),
    P("PH-05", "Wireless charging pad", 21.0, 4.0, False),
    P("TY-01", "Wooden building blocks, 100 pieces, ages 2+", 27.0, 4.7),
    P("TY-02", "1000-piece jigsaw puzzle, mountain landscape", 16.0, 4.5),
    P("TY-03", "Remote-control car, ages 8+", 42.0, 4.1),
]
IN_STOCK = {p["id"] for p in CATALOG if p["in_stock"]}


# Checks take the result list and return an error string or None.
def includes_any(*ids):
    return lambda r: None if {p["id"] for p in r} & set(ids) else f"none of {ids} returned"


def excludes(*ids):
    return lambda r: next((f"{p['id']} must not be returned" for p in r if p["id"] in ids), None)


def empty(r):
    return None if not r else f"expected empty, got {[p['id'] for p in r]}"


def first_in(*ids):
    return lambda r: None if r and r[0]["id"] in ids else f"first should be one of {ids}, got {[p['id'] for p in r][:1]}"


def top_in(n, *ids):
    return lambda r: None if {p["id"] for p in r[:n]} & set(ids) else f"none of {ids} in top {n}"


def before(a, b):
    def f(r):
        ids = [p["id"] for p in r]
        if a not in ids:
            return f"{a} missing"
        return f"{b} should not precede {a}" if b in ids and ids.index(b) < ids.index(a) else None
    return f


def at_most(n):
    return lambda r: None if len(r) <= n else f"{len(r)} results, wanted at most {n}"


def at_least(n):
    return lambda r: None if len(r) >= n else f"{len(r)} results, wanted at least {n}"


def only_from(*ids):
    return lambda r: next((f"{p['id']} is unrelated" for p in r if p["id"] not in ids), None)


def reasons_filled(r):
    return next((f"{p['id']} has empty reason" for p in r if not p["reason"]), None)


def reasons_in(words):
    return lambda r: None if r and all(any(w in p["reason"].lower() for w in words) for p in r) else "reasons not in expected language"


CASES = [
    # (name, query, limit, checks)
    ("need_rain_running", "headphones for running in the rain", 5,
     [first_in("HP-02"), excludes("HP-05", "HP-04", "HP-03"), at_most(3)]),
    ("need_commute_quiet", "something to block out the noise on my train commute", 5,
     [first_in("HP-01"), excludes("KT-06", "TY-03")]),
    ("need_light_travel_laptop", "laptop I can carry all day when travelling", 3,
     [first_in("LP-01"), excludes("LP-02")]),
    ("need_gaming", "I want to play the latest games at high settings", 5,
     [first_in("LP-02"), excludes("LP-03", "TY-01")]),
    ("need_phone_dying", "my phone battery never lasts a whole day out", 5,
     [first_in("PH-04"), excludes("PH-03", "KT-06")]),
    ("need_toddler_gift", "birthday present for my 2 year old", 5,
     [includes_any("TY-01"), excludes("TY-03", "TY-02", "SP-04")]),
    ("need_espresso_home", "I miss good coffee at home, want to make it myself", 5,
     [top_in(2, "KT-04", "KT-05"), excludes("KT-03", "SP-05", "HP-01")]),
    ("need_seared_steak", "best way to get a crust on a steak", 3,
     [first_in("KT-02"), excludes("KT-06", "KT-04")]),
    ("need_run_at_night", "stay visible when running after dark", 5,
     [includes_any("SP-06"), excludes("SP-03", "SP-04", "KT-02")]),
    ("need_kids_hearing", "headphones for my 6 year old that protect hearing", 5,
     [first_in("HP-06"), excludes("HP-04", "KT-01")]),
    ("need_home_workout", "start working out at home with no gym", 5,
     [includes_any("SP-04", "SP-03"), excludes("LP-02", "KT-04", "PH-04")]),
    ("need_protect_phone", "I keep dropping my phone", 5,
     [first_in("PH-03"), excludes("PH-01", "HP-02")]),
    # order: best for the search, not best rated
    ("order_trail_not_rating", "shoes for muddy trails", 5,
     [first_in("SP-01"), before("SP-01", "SP-02")]),
    ("order_cheap_earbuds", "cheapest wired earbuds", 3,
     [first_in("HP-03")]),
    ("order_cable", "USB-C cable", 5,
     [first_in("PH-02")]),
    # out-of-stock best match must not appear
    ("oos_swimming", "waterproof headphones for swimming laps", 5,
     [excludes("HP-05")]),
    ("oos_wireless_charger", "wireless charging pad", 5,
     [excludes("PH-05")]),
    # honest empty
    ("empty_pasta", "gluten-free pasta", 5, [empty]),
    ("empty_car_tyres", "winter tyres for my car", 5, [empty]),
    ("empty_garden", "lawn mower", 5, [empty]),
    # few that fit beat five that fill
    ("few_dumbbells", "dumbbells", 5,
     [first_in("SP-04"), at_most(2)]),
    ("few_puzzle", "jigsaw puzzle for adults", 5,
     [first_in("TY-02"), at_most(2)]),
    # negation / constraint
    ("not_wireless", "headphones that are not wireless", 5,
     [excludes("HP-01", "HP-02"), includes_any("HP-03", "HP-04")]),
    ("under_budget", "headphones under 30 euros", 5,
     [excludes("HP-01", "HP-02", "HP-04"), includes_any("HP-03", "HP-06")]),
    # limit
    ("limit_one", "kitchen cookware", 1,
     [at_most(1), at_least(1), only_from("KT-01", "KT-02", "KT-03")]),
    ("limit_two_broad", "things for a runner", 2,
     [at_most(2), at_least(1), only_from("SP-01", "SP-02", "SP-05", "SP-06", "HP-02")]),
    # other language
    ("italian_query", "scarpe da corsa per il fango", 3,
     [first_in("SP-01"), reasons_filled]),
    # (reason language is free per the charter, so it is not checked)
    ("italian_need", "una pentola per cucinare la carne", 3,
     [includes_any("KT-02", "KT-03"), excludes("KT-06", "KT-04")]),
    ("reasons_present", "laptop for a student on a budget", 3,
     [first_in("LP-03"), reasons_filled]),
]


class CountingModel:
    def __init__(self, fn):
        self.fn, self.calls = fn, 0

    def __call__(self, prompt):
        self.calls += 1
        return self.fn(prompt)


def claude(prompt):
    out = subprocess.run(CMD, input=prompt, capture_output=True, text=True, encoding="utf-8",
                         cwd=tempfile.gettempdir(), timeout=180)
    if out.returncode != 0:
        raise RuntimeError(out.stderr.strip()[:300])
    return out.stdout


def run_case(case, model_fn):
    name, query, limit, checks = case
    model = CountingModel(model_fn)
    try:
        result = recommend_products(query, CATALOG, model, limit=limit)
    except Exception as e:  # infrastructure failure counts as a failure
        return name, [f"error: {e}"], []
    errors = []
    if model.calls != 1:
        errors.append(f"{model.calls} model calls")
    ids = [p["id"] for p in result]
    if len(set(ids)) != len(ids) or len(ids) > limit or not set(ids) <= IN_STOCK:
        errors.append(f"invalid ids {ids}")
    for p in result:
        src = next(c for c in CATALOG if c["id"] == p["id"])
        if (p["name"], p["price"], p["rating"]) != (src["name"], src["price"], src["rating"]) or len(p["reason"]) > 80:
            errors.append(f"bad data for {p['id']}")
    errors += [e for e in (c(result) for c in checks) if e]
    return name, errors, [f"{p['id']}: {p['reason']}" for p in result]


def mechanical():
    """Deterministic contract cases: the model must not be called."""
    def never(prompt):
        raise AssertionError("model called")

    out = []
    for name, args in [
        ("mech_blank", ("   ", CATALOG)),
        ("mech_nothing_in_stock", ("headphones", [dict(p, in_stock=False) for p in CATALOG])),
    ]:
        try:
            ok = recommend_products(*args, never) == []
            out.append((name, [] if ok else ["not empty"], []))
        except Exception as e:
            out.append((name, [f"error: {e}"], []))
    try:
        recommend_products("x", CATALOG, never, limit=0)
        out.append(("mech_limit_zero", ["no error"], []))
    except ValueError:
        out.append(("mech_limit_zero", [], []))
    return out


def main():
    args = sys.argv[1:]
    key = args[args.index("-k") + 1] if "-k" in args else ""
    fn = (lambda prompt: "") if "--dry" in args else claude
    cases = [c for c in CASES if key in c[0]]
    with ThreadPoolExecutor(max_workers=6) as ex:
        results = list(ex.map(lambda c: run_case(c, fn), cases))
    results += [r for r in mechanical() if key in r[0]]
    passed = 0
    for name, errors, got in results:
        passed += not errors
        print(("PASS " if not errors else "FAIL ") + name + ("" if not errors else " -- " + "; ".join(errors)))
        if errors:
            for line in got:
                print("       " + line)
    print(f"{passed / len(results):.2f}")


if __name__ == "__main__":
    main()
