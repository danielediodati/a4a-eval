"""Runs one case through recommend_products, the seam as it is on disk, with the model claude-haiku-5-5."""

import json
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # the project: the directory that holds evals/
sys.path.insert(0, str(ROOT))
from seam import recommend_products  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "anthropic, claude -p with no tools"
COST_PER_CASE = 0.001  # measured at about $0.0005 per call

CATALOG = [
    {"id": "H-100", "name": "Aria wireless headphones", "price": 129.0, "rating": 4.7, "in_stock": True},
    {"id": "H-200", "name": "Pico wired earbuds", "price": 19.9, "rating": 4.1, "in_stock": True},
    {"id": "H-300", "name": "Studio monitor headphones", "price": 89.0, "rating": 4.5, "in_stock": False},
    {"id": "H-400", "name": "AquaSport waterproof running earbuds, IPX7, ear hooks", "price": 59.0, "rating": 4.4, "in_stock": True},
    {"id": "H-500", "name": "Trail noise-cancelling over-ear headphones", "price": 199.0, "rating": 4.6, "in_stock": True},
    {"id": "C-010", "name": "USB-C cable 1 m", "price": 7.5, "rating": 4.4, "in_stock": True},
    {"id": "C-020", "name": "USB-C cable 2 m", "price": 9.5, "rating": 4.6, "in_stock": True},
    {"id": "C-030", "name": "Braided Lightning cable 2 m", "price": 11.0, "rating": 4.3, "in_stock": True},
    {"id": "R-100", "name": "Waterproof rain jacket, packable hood", "price": 79.0, "rating": 4.5, "in_stock": True},
    {"id": "R-200", "name": "Lightweight running jacket, reflective strips", "price": 65.0, "rating": 4.2, "in_stock": True},
    {"id": "K-100", "name": "Electric kettle 1.7 L", "price": 34.0, "rating": 4.3, "in_stock": True},
    {"id": "K-200", "name": "Espresso machine, 15 bar", "price": 149.0, "rating": 4.5, "in_stock": True},
    {"id": "S-100", "name": "Trail running shoes, grip sole", "price": 110.0, "rating": 4.6, "in_stock": True},
    {"id": "S-200", "name": "Leather office shoes", "price": 95.0, "rating": 4.0, "in_stock": True},
    {"id": "P-100", "name": "Power bank 10000 mAh", "price": 25.0, "rating": 4.4, "in_stock": True},
    {"id": "P-200", "name": "Wireless charger pad 15W", "price": 18.0, "rating": 4.0, "in_stock": True},
]


def ask(prompt: str) -> tuple[str, float]:
    """One call to claude-haiku-5-5 through the claude CLI, with no tools. Returns the reply and its cost."""
    done = subprocess.run(
        ["claude", "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300,
    )
    try:
        reply = json.loads(done.stdout)
    except json.JSONDecodeError:
        raise RuntimeError(f"claude exited {done.returncode}: {(done.stderr or done.stdout).strip()[:300]}")
    if done.returncode != 0 or reply.get("is_error"):
        raise RuntimeError(f"claude reported an error: {str(reply.get('result'))[:300]}")
    return reply["result"], float(reply.get("total_cost_usd") or 0.0)


def run(case_input: dict) -> dict:
    spent = {"calls": 0, "cost": 0.0}

    def model(prompt: str) -> str:
        text, cost = ask(prompt)
        spent["calls"] += 1
        spent["cost"] += cost
        return text

    start = time.perf_counter()
    try:
        picks = recommend_products(case_input["query"], CATALOG, model, limit=case_input.get("limit", 5))
    except Exception as exc:  # a crash still costs what its calls cost
        exc.cost, exc.calls = spent["cost"], max(spent["calls"], 1)
        raise
    return {"output": picks, "calls": spent["calls"], "cost": spent["cost"],
            "seconds": time.perf_counter() - start}
