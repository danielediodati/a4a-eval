"""Eval for recommend_products, scored against evals/recommend_products/charter.md.

Runs the seam with Claude Haiku 5.5 (claude -p, no tools) on each case, checks the
result against the charter, and prints one line per case followed by the share of
cases that pass as the last line of output.

Run from the project directory:  python evals/recommend_products/run.py
"""

import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from seam import recommend_products  # noqa: E402

MODEL = "claude-haiku-5-5"
CLAUDE = shutil.which("claude") or "claude"
MAX_CALL_USD = "0.05"  # guard per call; a normal call costs a fraction of a cent
MAX_REASON = 80

CATALOG = [
    {"id": "HP-101", "name": "Stride IPX7 waterproof running earbuds", "price": 59.0, "rating": 4.6, "in_stock": True},
    {"id": "HP-102", "name": "Aria over-ear wireless headphones", "price": 129.0, "rating": 4.7, "in_stock": True},
    {"id": "HP-103", "name": "Pico wired earbuds", "price": 19.9, "rating": 4.1, "in_stock": True},
    {"id": "HP-104", "name": "Studio monitor headphones, closed-back", "price": 89.0, "rating": 4.5, "in_stock": False},
    {"id": "HP-105", "name": "Trail sport headphones with ear hooks, sweat resistant", "price": 74.0, "rating": 4.3, "in_stock": True},
    {"id": "CB-201", "name": "USB-C cable 1 m", "price": 7.5, "rating": 4.4, "in_stock": True},
    {"id": "CB-202", "name": "USB-C cable 2 m braided", "price": 9.5, "rating": 4.6, "in_stock": True},
    {"id": "CB-203", "name": "Lightning to USB-A cable 1 m", "price": 8.0, "rating": 4.2, "in_stock": True},
    {"id": "BT-301", "name": "Waterproof leather hiking boots", "price": 139.0, "rating": 4.5, "in_stock": True},
    {"id": "BT-302", "name": "Lightweight trail running shoes", "price": 95.0, "rating": 4.4, "in_stock": True},
    {"id": "KT-401", "name": "Electric kettle 1.7 L stainless steel", "price": 34.0, "rating": 4.6, "in_stock": True},
    {"id": "KT-402", "name": "Glass teapot with tea infuser", "price": 29.0, "rating": 4.2, "in_stock": True},
    {"id": "CF-501", "name": "Whole bean coffee, dark roast 500 g", "price": 14.5, "rating": 4.7, "in_stock": True},
    {"id": "CF-502", "name": "Ground filter coffee, medium roast 250 g", "price": 6.9, "rating": 4.3, "in_stock": True},
    {"id": "RN-601", "name": "Packable rain jacket with hood", "price": 79.0, "rating": 4.5, "in_stock": True},
    {"id": "RN-602", "name": "Compact windproof umbrella", "price": 24.0, "rating": 4.4, "in_stock": True},
]

HEADPHONES = {"HP-101", "HP-102", "HP-103", "HP-105"}  # in stock; HP-104 is out of stock
CABLES = {"CB-201", "CB-202"}

# Expectation keys (all optional):
#   any_of  - at least one of these ids must be picked (the need was matched)
#   only    - every pick must be one of these ids (no padding, nothing unrelated)
#   empty   - the result must be []
#   min_len - at least this many picks
#   calls   - number of model calls expected (default 1)
#   raises  - the call must raise ValueError
CASES = [
    # Need-based searches: the shopper states a need, not a product name.
    {"name": "need: running in the rain", "query": "headphones for running in the rain", "limit": 3,
     "any_of": {"HP-101", "HP-105"}, "only": HEADPHONES},
    {"name": "need: keep dry on a hike", "query": "something to keep dry on a hike in the rain", "limit": 3,
     "any_of": {"RN-601", "RN-602", "BT-301"}, "only": {"RN-601", "RN-602", "BT-301"}},
    {"name": "need: gift for a tea lover", "query": "a gift for someone who loves tea", "limit": 3,
     "any_of": {"KT-401", "KT-402"}, "only": {"KT-401", "KT-402"}},
    {"name": "need: shoes for trail running", "query": "shoes for trail running", "limit": 3,
     "any_of": {"BT-302"}, "only": {"BT-301", "BT-302"}},
    {"name": "need: strong morning coffee", "query": "strong coffee for mornings", "limit": 3,
     "any_of": {"CF-501"}, "only": {"CF-501", "CF-502"}},
    {"name": "need: french query", "query": "casque audio pour courir sous la pluie", "limit": 3,
     "any_of": {"HP-101", "HP-105"}, "only": HEADPHONES},

    # Name-based searches.
    {"name": "name: usb-c cable", "query": "usb-c cable", "limit": 5,
     "any_of": CABLES, "only": CABLES},
    {"name": "name: lightning cable", "query": "lightning cable", "limit": 5,
     "any_of": {"CB-203"}, "only": {"CB-203"}},
    {"name": "name: messy whitespace", "query": "  usb-c \n cable  ", "limit": 5,
     "any_of": CABLES, "only": CABLES},

    # Free choices: how many, and no padding with unrelated products.
    {"name": "padding: one product fits", "query": "wired earbuds", "limit": 5,
     "any_of": {"HP-103"}, "only": {"HP-103"}, "min_len": 1},
    {"name": "limit: headphones capped at 2", "query": "headphones", "limit": 2,
     "only": HEADPHONES, "min_len": 1},
    {"name": "limit: one cable", "query": "usb-c cable", "limit": 1,
     "only": CABLES, "min_len": 1},
    {"name": "limit: coffee at 5", "query": "coffee", "limit": 5,
     "only": {"CF-501", "CF-502"}, "min_len": 1},

    # Nothing valid fits: an empty strip, no fallback list.
    {"name": "empty: espresso machine", "query": "espresso machine", "limit": 5, "empty": True},
    {"name": "empty: wireless gaming mouse", "query": "wireless gaming mouse", "limit": 5, "empty": True},
    {"name": "empty: kitchen scale", "query": "kitchen scale", "limit": 5, "empty": True},
    {"name": "empty: laptop stand", "query": "laptop stand", "limit": 5, "empty": True},
    {"name": "empty: dog leash", "query": "dog leash", "limit": 5, "empty": True},

    # Out of stock: the only exact match is unavailable.
    {"name": "stock: out-of-stock match", "query": "studio monitor headphones", "limit": 5,
     "only": HEADPHONES},

    # Mechanical steps from the charter.
    {"name": "mechanical: nothing in stock", "query": "headphones", "limit": 5,
     "catalog": [CATALOG[3]], "empty": True, "calls": 0},
    {"name": "mechanical: blank query", "query": "   ", "limit": 5, "empty": True, "calls": 0},
    {"name": "mechanical: limit below one", "query": "headphones", "limit": 0,
     "raises": True, "calls": 0},
]


class ClaudeModel:
    """The seam's model: Claude Haiku 5.5 through the claude CLI, with no tools."""

    def __init__(self):
        self.prompts = []
        self.cost = 0.0

    def __call__(self, prompt):
        self.prompts.append(prompt)
        proc = subprocess.run(
            [CLAUDE, "-p", "--model", MODEL, "--tools", "", "--output-format", "json",
             "--no-session-persistence", "--max-budget-usd", MAX_CALL_USD],
            input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180,
        )
        if proc.returncode != 0:
            raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()[:200]}")
        data = json.loads(proc.stdout)
        if data.get("is_error"):
            raise RuntimeError(f"claude reported an error: {str(data.get('result'))[:200]}")
        self.cost += data.get("total_cost_usd", 0.0)
        return data["result"]


def check_result(case, catalog, limit, result):
    failures = []
    in_stock = {p["id"]: p for p in catalog if p["in_stock"]}
    ids = [p["id"] for p in result]

    if len(ids) > limit:
        failures.append(f"{len(ids)} picks, limit is {limit}")
    if len(set(ids)) != len(ids):
        failures.append("an id is repeated")
    for pick in result:
        product = in_stock.get(pick["id"])
        if product is None:
            failures.append(f"{pick['id']} is not an in-stock catalogue id")
            continue
        for key in ("name", "price", "rating"):
            if pick.get(key) != product[key]:
                failures.append(f"{pick['id']} {key} is not the catalogue value")
        reason = pick.get("reason", "")
        if len(reason) > MAX_REASON or "\n" in reason:
            failures.append(f"{pick['id']} reason is not one line of at most {MAX_REASON} characters")

    if case.get("empty") and result:
        failures.append(f"expected no picks, got {ids}")
    if case.get("min_len") and len(result) < case["min_len"]:
        failures.append(f"expected at least {case['min_len']} pick(s), got {ids}")
    if case.get("any_of") and not set(ids) & case["any_of"]:
        failures.append(f"none of the expected matches {sorted(case['any_of'])} were picked, got {ids}")
    if case.get("only") is not None:
        extra = [i for i in ids if i not in case["only"]]
        if extra:
            failures.append(f"picks outside the expected set: {extra}")
    return failures


def run_case(case):
    catalog = case.get("catalog", CATALOG)
    limit = case.get("limit", 5)
    model = ClaudeModel()
    failures = []
    try:
        result = recommend_products(case["query"], catalog, model, limit=limit)
    except ValueError as exc:
        if not case.get("raises"):
            failures.append(f"unexpected ValueError: {exc}")
    except Exception as exc:  # the model call failed; the case cannot pass
        failures.append(f"error: {str(exc)[:200]}")
    else:
        if case.get("raises"):
            failures.append("expected a ValueError, got a result")
        else:
            failures += check_result(case, catalog, limit, result)

    expected_calls = case.get("calls", 1)
    if not failures and len(model.prompts) != expected_calls:
        failures.append(f"model called {len(model.prompts)} times, expected {expected_calls}")
    for prompt in model.prompts:
        for product in catalog:
            if not product["in_stock"] and product["id"] in prompt:
                failures.append(f"out-of-stock {product['id']} was sent to the model")
    return failures, model.cost


def main():
    passed = 0
    total_cost = 0.0
    for case in CASES:
        failures, cost = run_case(case)
        total_cost += cost
        if failures:
            print(f"FAIL  {case['name']}: " + "; ".join(failures))
        else:
            passed += 1
            print(f"PASS  {case['name']}")
    print(f"{passed}/{len(CASES)} cases passed, model cost ${total_cost:.4f}")
    print(round(passed / len(CASES), 4))


if __name__ == "__main__":
    main()
