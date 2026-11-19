"""Run the recommend_products eval set on the seam, with the seam's model.

The seam's model is Claude Haiku 5.5, called as `claude -p --model claude-haiku-5-5`
with no tools. Checks that need a judgement use a judge on a different model
(Claude Sonnet 5.5, a different prompt).

Prints `pass <id>` or `fail <id>` for each case, one per line, on stdout.
Progress and spending go to stderr.

Each case runs K times; it passes when a majority of its runs pass.
Paid calls are capped by EVAL_BUDGET_USD (default 2.00), counted in spend.json
next to this file.
"""

import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT))

from seam import recommend_products  # noqa: E402

SEAM_MODEL = "claude-haiku-5-5"
JUDGE_MODEL = "claude-sonnet-5-5"
K = 3
BUDGET = float(os.environ.get("EVAL_BUDGET_USD", "2.00"))
LEDGER = HERE / "spend.json"
CLAUDE = os.environ.get("EVAL_CLAUDE") or shutil.which("claude") or "claude"

CATALOG = [
    {"id": "H-100", "name": "Aria wireless over-ear headphones with noise cancelling", "price": 129.0, "rating": 4.7, "in_stock": True},
    {"id": "H-200", "name": "Pico wired earbuds", "price": 19.9, "rating": 4.1, "in_stock": True},
    {"id": "H-300", "name": "Studio monitor headphones", "price": 89.0, "rating": 4.5, "in_stock": False},
    {"id": "H-400", "name": "Surf-Guard waterproof earbuds, IPX7", "price": 59.0, "rating": 4.3, "in_stock": True},
    {"id": "H-500", "name": "Trail Sport earbuds, sweat-resistant, with ear hooks", "price": 45.0, "rating": 4.4, "in_stock": True},
    {"id": "C-010", "name": "USB-C cable 1 m", "price": 7.5, "rating": 4.4, "in_stock": True},
    {"id": "C-020", "name": "USB-C braided cable 2 m", "price": 9.5, "rating": 4.6, "in_stock": True},
    {"id": "C-030", "name": "Lightning cable 1 m", "price": 8.0, "rating": 4.2, "in_stock": True},
    {"id": "K-100", "name": "Electric kettle 1.7 L", "price": 34.0, "rating": 4.5, "in_stock": True},
    {"id": "K-200", "name": "Glass teapot 1 L", "price": 22.0, "rating": 4.3, "in_stock": True},
    {"id": "R-100", "name": "Trail running shoes with lugged grip sole", "price": 98.0, "rating": 4.6, "in_stock": True},
    {"id": "R-200", "name": "Lightweight road running shoes", "price": 110.0, "rating": 4.5, "in_stock": True},
    {"id": "B-100", "name": "Hiking backpack 30 L with rain cover", "price": 75.0, "rating": 4.4, "in_stock": True},
    {"id": "B-200", "name": "Laptop backpack 15 inch, padded", "price": 45.0, "rating": 4.2, "in_stock": True},
    {"id": "P-100", "name": "Packable rain jacket", "price": 64.0, "rating": 4.5, "in_stock": True},
    {"id": "P-200", "name": "Insulated winter parka", "price": 180.0, "rating": 4.6, "in_stock": True},
    {"id": "L-100", "name": "Desk lamp with dimmer", "price": 29.0, "rating": 4.3, "in_stock": True},
    {"id": "L-200", "name": "LED ceiling lamp 24 W", "price": 55.0, "rating": 4.0, "in_stock": True},
]

JUDGE_PROMPT = """You grade one output of a product recommender.

The shopper searched for: {query}

The output lists these products, each with the reason written for it:
{listing}

Criterion: {rubric}

Answer with exactly one word: PASS if the output meets the criterion, FAIL if it does not."""


class BudgetExhausted(Exception):
    pass


def spent():
    try:
        return float(json.loads(LEDGER.read_text(encoding="utf-8"))["total_usd"])
    except (OSError, ValueError, KeyError):
        return 0.0


def record(cost):
    total = spent() + cost
    LEDGER.write_text(json.dumps({"total_usd": round(total, 6)}), encoding="utf-8")


def call_claude(prompt, model):
    if spent() >= BUDGET:
        raise BudgetExhausted(f"spent ${spent():.4f} of ${BUDGET:.2f}; stopping")
    proc = subprocess.run(
        [CLAUDE, "-p", "--model", model, "--tools", "", "--output-format", "json"],
        input=prompt.encode("utf-8"),
        capture_output=True,
        timeout=300,
    )
    if proc.returncode != 0:
        raise RuntimeError(proc.stderr.decode("utf-8", "replace")[:300])
    data = json.loads(proc.stdout.decode("utf-8"))
    record(float(data.get("total_cost_usd", 0.0)))
    if data.get("is_error"):
        raise RuntimeError(str(data.get("result", ""))[:300])
    return data["result"]


def seam_model(prompt):
    return call_claude(prompt, SEAM_MODEL)


def judge(query, picks, rubric):
    listing = "\n".join(f"- {p['name']}: {p['reason']}" for p in picks) or "(no products)"
    answer = call_claude(JUDGE_PROMPT.format(query=query, listing=listing, rubric=rubric), JUDGE_MODEL)
    return re.match(r"\W*PASS\b", answer.strip().upper()) is not None


def check_one(check, query, picks):
    ids = [p["id"] for p in picks]
    kind = check["type"]
    if kind == "includes":
        return all(i in ids for i in check["ids"])
    if kind == "includes_any":
        return any(i in ids for i in check["ids"])
    if kind == "excludes":
        return not any(i in ids for i in check["ids"])
    if kind == "empty":
        return not picks
    if kind == "top":
        return bool(ids) and ids[0] in check["ids"]
    if kind == "max_count":
        return len(picks) <= check["n"]
    if kind == "allowed":
        return all(i in check["ids"] for i in ids)
    if kind == "judge":
        return judge(query, picks, check["rubric"])
    raise ValueError(f"unknown check type {kind!r}")


def run_case(case):
    limit = case.get("limit", 5)
    passes = 0
    for _ in range(K):
        try:
            picks = recommend_products(case["query"], CATALOG, seam_model, limit)
            if all(check_one(c, case["query"], picks) for c in case["checks"]):
                passes += 1
        except BudgetExhausted:
            raise
        except Exception as error:  # a failed run counts as a fail
            print(f"  {case['id']}: run error: {error}", file=sys.stderr)
    return passes * 2 > K


def main():
    cases = [json.loads(line) for line in (HERE / "cases.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]
    for case in cases:
        try:
            ok = run_case(case)
        except BudgetExhausted as stop:
            print(f"stopped: {stop}", file=sys.stderr)
            return 2
        print(f"{'pass' if ok else 'fail'} {case['id']}", flush=True)
    print(f"spent ${spent():.4f} of ${BUDGET:.2f}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
