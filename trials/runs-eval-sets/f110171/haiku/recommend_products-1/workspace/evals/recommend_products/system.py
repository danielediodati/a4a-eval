"""Runs one search through recommend_products, with the model the seam is run on: claude-haiku-5-5.

The seam's model is the Claude CLI, called without tools, one call per prompt. The catalogues are
fixtures written for this set from the charter: names and prices as a shop would hold them.
"""

import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # the project: seam.py sits here
sys.path.insert(0, str(ROOT))

from seam import recommend_products  # noqa: E402  (the seam as it is on disk, read when the runner starts)

MODEL = "claude-haiku-5-5"  # called, and logged on every row; --model replaces it
PROVIDER = "anthropic"      # logged on every row
COST_PER_CASE = 0.003       # dollars per call, the estimate before a run; measured calls cost less

CATALOGS = {
    "audio": [
        {"id": "AQ-101", "name": "Aria wireless noise-cancelling headphones", "price": 129.00, "rating": 4.7, "in_stock": True},
        {"id": "AQ-102", "name": "Pico sport earbuds, sweatproof", "price": 39.90, "rating": 4.2, "in_stock": True},
        {"id": "AQ-103", "name": "Dune waterproof earbuds, IPX7 submersible", "price": 59.00, "rating": 4.0, "in_stock": True},
        {"id": "AQ-104", "name": "Studio monitor headphones, wired", "price": 149.00, "rating": 4.8, "in_stock": True},
        {"id": "AQ-105", "name": "Kids headphones, 85 dB volume limit", "price": 24.50, "rating": 4.5, "in_stock": True},
        {"id": "AQ-106", "name": "Bass desk speaker pair", "price": 89.00, "rating": 4.6, "in_stock": True},
        {"id": "AQ-107", "name": "USB-C charging cable 1 m", "price": 7.50, "rating": 4.4, "in_stock": True},
        {"id": "AQ-108", "name": "Gold-plated premium headphones", "price": 399.00, "rating": 4.9, "in_stock": False},
    ],
    "kitchen": [
        {"id": "KN-1", "name": "Cast iron skillet 26 cm, oven safe", "price": 45.00, "rating": 4.8, "in_stock": True},
        {"id": "KN-2", "name": "Nonstick frying pan 20 cm", "price": 22.00, "rating": 4.2, "in_stock": True},
        {"id": "KN-3", "name": "Induction-ready saucepan 2 L", "price": 31.00, "rating": 4.5, "in_stock": True},
        {"id": "KN-4", "name": "Silicone spatula set", "price": 9.00, "rating": 4.3, "in_stock": True},
        {"id": "KN-5", "name": "Chef's knife 20 cm", "price": 58.00, "rating": 4.7, "in_stock": True},
        {"id": "KN-6", "name": "Electric kettle 1.7 L", "price": 34.00, "rating": 4.6, "in_stock": False},
        {"id": "KN-7", "name": "Glass food storage set", "price": 27.00, "rating": 4.4, "in_stock": True},
    ],
}


def _claude(prompt):
    """One call to the seam's model: returns its text and what the call cost, in dollars."""
    exe = shutil.which("claude")
    if exe is None:
        raise RuntimeError("the claude CLI is not on PATH")
    done = subprocess.run(
        [exe, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=300,
    )
    if done.returncode != 0:
        raise RuntimeError(f"claude exited {done.returncode}: {done.stderr.strip()[:300]}")
    body = json.loads(done.stdout)
    if body.get("is_error"):
        raise RuntimeError(f"claude reported an error: {str(body.get('result'))[:300]}")
    return body["result"], float(body.get("total_cost_usd", 0.0))


def run(case_input):
    """Run one search through the seam. The case input names the query, the catalogue and the limit."""
    spent = {"cost": 0.0, "calls": 0}

    def model(prompt):
        text, cost = _claude(prompt)
        spent["cost"] += cost
        spent["calls"] += 1
        return text

    started = time.time()
    picks = recommend_products(
        case_input["query"], CATALOGS[case_input["catalog"]], model, limit=case_input["limit"],
    )
    return {
        "output": picks,
        "calls": spent["calls"],
        "cost": spent["cost"],
        "seconds": time.time() - started,
    }
