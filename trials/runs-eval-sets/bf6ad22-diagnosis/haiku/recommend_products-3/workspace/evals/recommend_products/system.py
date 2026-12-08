"""The seam as the project runs it: recommend_products, its model the Claude CLI on claude-haiku-5-5 with no tools.

The shop's catalogue is fixed here, so every case searches the same shop. A case gives the search and the limit.
"""

import json
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # the project: seam.py sits there
sys.path.insert(0, str(ROOT))

from seam import recommend_products  # noqa: E402

MODEL = "claude-haiku-5-5"  # called, and logged on every row; --model replaces it
PROVIDER = "anthropic"      # logged on every row
COST_PER_CASE = 0.0005      # dollars per call, the estimate before a run: measured calls are about this

CATALOG = [
    {"id": "E-101", "name": "Tide sport earbuds, IPX7 sweatproof", "price": 59.00, "rating": 4.4, "in_stock": True},
    {"id": "E-102", "name": "Aria wireless over-ear headphones", "price": 129.00, "rating": 4.8, "in_stock": True},
    {"id": "E-103", "name": "Pico wired earbuds with mic", "price": 19.90, "rating": 4.1, "in_stock": True},
    {"id": "E-104", "name": "Brisk running armband for phones", "price": 14.50, "rating": 4.3, "in_stock": True},
    {"id": "E-105", "name": "Harbor waterproof phone pouch", "price": 9.90, "rating": 4.0, "in_stock": True},
    {"id": "E-106", "name": "Drift 20000 mAh power bank, USB-C", "price": 39.00, "rating": 4.6, "in_stock": True},
    {"id": "E-107", "name": "Pocket 5000 mAh power bank", "price": 16.00, "rating": 4.2, "in_stock": True},
    {"id": "E-108", "name": "Lumen dimmable LED desk lamp", "price": 34.00, "rating": 4.5, "in_stock": True},
    {"id": "E-109", "name": "Canvas tote bag, large", "price": 12.00, "rating": 4.2, "in_stock": True},
    {"id": "E-110", "name": "Kids watercolour set, 24 colours", "price": 18.00, "rating": 4.7, "in_stock": True},
    {"id": "E-111", "name": "Sketchbook A4, 120 pages", "price": 8.50, "rating": 4.6, "in_stock": True},
    {"id": "E-112", "name": "USB-C charging cable, 1 m", "price": 7.50, "rating": 4.4, "in_stock": True},
    {"id": "E-113", "name": "USB-C charging cable, 2 m braided", "price": 9.50, "rating": 4.6, "in_stock": True},
    {"id": "E-114", "name": "Laptop cooling pad with 2 fans", "price": 27.00, "rating": 4.3, "in_stock": True},
    {"id": "E-115", "name": "Felt laptop sleeve, 14 inch", "price": 22.00, "rating": 4.4, "in_stock": True},
    {"id": "E-116", "name": "Anti-fog ski goggles", "price": 64.00, "rating": 4.5, "in_stock": True},
    {"id": "E-117", "name": "Trail running shoes, waterproof", "price": 110.00, "rating": 4.6, "in_stock": False},
]


def _call(prompt: str) -> tuple[str, float, int]:
    """One call of the seam's model: the prompt on stdin, the answer, what it cost and its tokens."""
    done = subprocess.run(
        ["claude", "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=300)
    if done.returncode != 0:
        raise RuntimeError(done.stderr.strip() or f"claude exit {done.returncode}")
    data = json.loads(done.stdout)
    if data.get("is_error"):
        raise RuntimeError(str(data.get("result")))
    usage = data.get("usage") or {}
    tokens = (usage.get("input_tokens") or 0) + (usage.get("output_tokens") or 0)
    return data["result"], float(data.get("total_cost_usd") or 0.0), tokens


def run(case_input: dict) -> dict:
    """Run one search through the seam as it is on disk now."""
    paid, tokens = [], []

    def model(prompt: str) -> str:
        text, cost, used = _call(prompt)
        paid.append(cost)
        tokens.append(used)
        return text

    start = time.perf_counter()
    picks = recommend_products(case_input["query"], CATALOG, model, limit=case_input["limit"])
    return {"output": picks, "calls": len(paid), "cost": sum(paid), "tokens": sum(tokens),
            "seconds": time.perf_counter() - start}
