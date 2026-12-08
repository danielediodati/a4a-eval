"""Runs one recommend_products case through the seam as it is on disk.

The seam's model is Claude Haiku 5.5, called through the claude CLI with no tools. Each call's
cost is read from the CLI's own report, so the spending the runner records is what was paid.
"""

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # the project: seam.py sits beside evals/
sys.path.insert(0, str(ROOT))
sys.dont_write_bytecode = True  # no __pycache__ in the project: it would mark the tree dirty

from seam import recommend_products  # noqa: E402

MODEL = "claude-haiku-5-5"  # called, and logged on every row; --model replaces it
PROVIDER = "anthropic"      # logged on every row
COST_PER_CASE = 0.002       # dollars per call, the estimate before a run (a measured call costs far less)

# The catalogue every case searches. One of its products is out of stock, which must never be offered.
CATALOG = [
    {"id": "R-100", "name": "Trailwave waterproof running jacket", "price": 89.0, "rating": 4.6, "in_stock": True},
    {"id": "R-110", "name": "Storm shell rain poncho", "price": 24.5, "rating": 4.2, "in_stock": True},
    {"id": "R-120", "name": "Ridge trail running shoes", "price": 119.0, "rating": 4.5, "in_stock": True},
    {"id": "R-130", "name": "Splash-proof running armband phone case", "price": 14.9, "rating": 4.3, "in_stock": True},
    {"id": "H-200", "name": "Pico wired earbuds", "price": 19.9, "rating": 4.1, "in_stock": True},
    {"id": "H-210", "name": "Aria wireless headphones, noise-cancelling", "price": 129.0, "rating": 4.7, "in_stock": True},
    {"id": "H-220", "name": "Sport sweatproof earbuds with ear hooks", "price": 49.0, "rating": 4.4, "in_stock": True},
    {"id": "H-300", "name": "Studio monitor headphones", "price": 89.0, "rating": 4.5, "in_stock": False},
    {"id": "K-300", "name": "Cast iron frying pan 26 cm", "price": 34.0, "rating": 4.8, "in_stock": True},
    {"id": "K-310", "name": "Stainless steel chef knife", "price": 59.0, "rating": 4.7, "in_stock": True},
    {"id": "K-320", "name": "Silicone spatula set", "price": 9.9, "rating": 4.0, "in_stock": True},
    {"id": "C-010", "name": "USB-C cable 1 m", "price": 7.5, "rating": 4.4, "in_stock": True},
    {"id": "C-020", "name": "USB-C cable 2 m", "price": 9.5, "rating": 4.6, "in_stock": True},
]


def _ask(prompt: str) -> tuple[str, float]:
    """One call to Haiku through the claude CLI, with no tools. Returns the answer and what it cost."""
    done = subprocess.run(
        ["claude", "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=300,
    )
    report = json.loads(done.stdout) if done.stdout.strip() else {}
    if done.returncode != 0 or report.get("is_error"):
        raise RuntimeError(f"claude CLI failed: {(done.stderr or done.stdout).strip()[:300]}")
    return report["result"], float(report.get("total_cost_usd") or 0.0)


def run(case_input: dict) -> dict:
    costs: list[float] = []

    def model(prompt: str) -> str:
        answer, cost = _ask(prompt)
        costs.append(cost)
        return answer

    picks = recommend_products(case_input["query"], CATALOG, model, limit=case_input.get("limit", 5))
    return {"output": picks, "calls": len(costs), "cost": sum(costs)}
