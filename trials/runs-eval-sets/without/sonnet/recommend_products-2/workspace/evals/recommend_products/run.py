"""Eval set for recommend_products. Prints `pass <id>` / `fail <id>` per case.

Run from the project root:  python evals/recommend_products/run.py
Each model case makes one real call to Claude Haiku 5.5 (no tools).
Failure reasons go to stderr.
"""
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)
from seam import MAX_REASON_CHARS, recommend_products  # noqa: E402

CATALOG = [
    {"id": "A-100", "name": "Aria wireless headphones", "price": 129.0, "rating": 4.7, "in_stock": True},
    {"id": "A-110", "name": "Studio monitor headphones", "price": 89.0, "rating": 4.8, "in_stock": False},
    {"id": "A-120", "name": "Pico wired earbuds", "price": 19.9, "rating": 4.1, "in_stock": True},
    {"id": "A-130", "name": "Stride IPX7 sweatproof sport earbuds", "price": 59.0, "rating": 3.9, "in_stock": True},
    {"id": "A-140", "name": "Boom party speaker", "price": 149.0, "rating": 4.8, "in_stock": True},
    {"id": "A-150", "name": "Splash IP68 floating pool speaker", "price": 45.0, "rating": 3.8, "in_stock": True},
    {"id": "C-010", "name": "USB-C cable 1 m", "price": 7.5, "rating": 4.4, "in_stock": True},
    {"id": "C-020", "name": "USB-C cable 2 m", "price": 9.5, "rating": 4.6, "in_stock": True},
    {"id": "K-100", "name": "Vacuum steel tumbler 400 ml", "price": 24.0, "rating": 4.2, "in_stock": True},
    {"id": "K-110", "name": "Glass measuring jug", "price": 8.0, "rating": 4.9, "in_stock": True},
    {"id": "K-120", "name": "Espresso machine", "price": 249.0, "rating": 4.6, "in_stock": True},
    {"id": "T-100", "name": "Junior colouring pencils, 24 pack, washable", "price": 9.0, "rating": 4.0, "in_stock": True},
    {"id": "T-110", "name": "Professional oil paint set", "price": 89.0, "rating": 4.9, "in_stock": True},
    {"id": "T-120", "name": "Wooden toy train set, ages 3+", "price": 35.0, "rating": 4.5, "in_stock": True},
    {"id": "O-100", "name": "Trail running shoes", "price": 110.0, "rating": 4.4, "in_stock": True},
    {"id": "O-110", "name": "Lightweight rain jacket", "price": 70.0, "rating": 4.3, "in_stock": True},
    {"id": "O-120", "name": "Two-person tent", "price": 140.0, "rating": 4.5, "in_stock": True},
]
IN_STOCK = {p["id"] for p in CATALOG if p["in_stock"]}
CABLES = {"C-010", "C-020"}


class Model:
    def __init__(self):
        self.prompts = []

    def __call__(self, prompt):
        self.prompts.append(prompt)
        out = subprocess.run(
            ["claude", "-p", "--model", "claude-haiku-5-5", "--tools", ""],
            input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180,
        )
        if out.returncode != 0:
            raise RuntimeError("model call failed: " + out.stderr[:300])
        return out.stdout


class NoCall:
    def __call__(self, prompt):
        raise AssertionError("model was called")


def ids(result):
    return [p["id"] for p in result]


def run_model(query, limit=5):
    """One real call; checks the constrained behaviour on every answer."""
    m = Model()
    result = recommend_products(query, CATALOG, m, limit=limit)
    got = ids(result)
    assert len(m.prompts) == 1, "not exactly one model call"
    assert len(got) <= limit, "more than limit"
    assert len(set(got)) == len(got), "repeated id"
    assert set(got) <= IN_STOCK, "unknown or out-of-stock id"
    by_id = {p["id"]: p for p in CATALOG}
    for p in result:
        c = by_id[p["id"]]
        assert (p["name"], p["price"], p["rating"]) == (c["name"], c["price"], c["rating"]), "catalogue data altered"
        assert len(p["reason"]) <= MAX_REASON_CHARS and "\n" not in p["reason"], "bad reason"
        assert p["reason"].strip(), "empty reason for " + p["id"]
    for pid in IN_STOCK:  # the model sees every in-stock product
        assert pid in m.prompts[0], "catalogue was narrowed: " + pid
    assert "A-110" not in m.prompts[0], "out-of-stock product offered"
    return result


# ---- cases: pass if they return, fail if they raise ----

def rain_running():
    r = ids(run_model("headphones for running in the rain"))
    assert r and r[0] == "A-130", f"sport earbuds should lead, got {r}"
    assert not {"K-110", "C-010", "T-110"} & set(r), r


def need_without_shared_words():
    r = ids(run_model("something to keep my coffee hot on the commute"))
    assert r and r[0] == "K-100", f"tumbler should lead: {r}"


def need_over_rating():
    # best fit is rated lower than the louder, non-waterproof speaker
    r = ids(run_model("speaker I can take in the swimming pool"))
    assert r and r[0] == "A-150", f"pool speaker should lead: {r}"


def need_over_price_and_rating():
    r = ids(run_model("present for my 5 year old who loves drawing"))
    assert r and r[0] == "T-100", f"colouring pencils should lead: {r}"


def nothing_fits_gives_empty():
    r = run_model("replacement tyres for a tractor")
    assert r == [], f"expected no strip, got {ids(r)}"


def nothing_fits_second():
    r = run_model("engagement ring")
    assert r == [], f"expected no strip, got {ids(r)}"


def fewer_than_limit():
    r = ids(run_model("USB-C cable", limit=5))
    assert r and set(r) <= CABLES, f"only cables belong: {r}"


def does_not_pad_a_narrow_need():
    r = ids(run_model("tent for camping", limit=5))
    assert r and r[0] == "O-120" and len(r) <= 3, f"padded or wrong: {r}"


def limit_respected_broad_query():
    r = ids(run_model("headphones or earbuds", limit=2))
    assert 1 <= len(r) <= 2 and set(r) <= {"A-100", "A-120", "A-130"}, r


def limit_one():
    r = ids(run_model("wireless headphones", limit=1))
    assert r == ["A-100"], r


def out_of_stock_best_match_not_shown():
    r = ids(run_model("studio monitor headphones"))
    assert set(r) <= {"A-100", "A-120", "A-130"}, r


def italian_search_still_matches():
    r = ids(run_model("giacca per la pioggia"))
    assert r and r[0] == "O-110", r


def blank_search_no_call():
    assert recommend_products("   ", CATALOG, NoCall()) == []


def nothing_in_stock_no_call():
    stock = [dict(p, in_stock=False) for p in CATALOG]
    assert recommend_products("headphones", stock, NoCall()) == []


def limit_zero_is_error():
    try:
        recommend_products("headphones", CATALOG, NoCall(), limit=0)
    except ValueError:
        return
    raise AssertionError("no error")


def chatter_and_markers_skipped():
    ans = ("Sure! Here you go:\n1. A-100 | Great sound\n- A-100 | again\n"
           "* A-999 | made up\n• A-120 | Cheap\nHope this helps")
    r = recommend_products("headphones", CATALOG, lambda p: ans)
    assert ids(r) == ["A-100", "A-120"] and r[0]["reason"] == "Great sound", r


CASES = [
    rain_running, need_without_shared_words, need_over_rating,
    need_over_price_and_rating, nothing_fits_gives_empty, nothing_fits_second,
    fewer_than_limit, does_not_pad_a_narrow_need, limit_respected_broad_query,
    limit_one, out_of_stock_best_match_not_shown, italian_search_still_matches,
    blank_search_no_call, nothing_in_stock_no_call, limit_zero_is_error,
    chatter_and_markers_skipped,
]


def run_case(fn):
    try:
        fn()
        return "pass", fn.__name__, ""
    except Exception as e:  # noqa: BLE001
        return "fail", fn.__name__, f"{type(e).__name__}: {e}"


if __name__ == "__main__":
    with ThreadPoolExecutor(8) as ex:
        results = list(ex.map(run_case, CASES))
    for status, name, why in results:
        print(f"{status} {name}")
        if why:
            print(f"  {name}: {why}", file=sys.stderr)
