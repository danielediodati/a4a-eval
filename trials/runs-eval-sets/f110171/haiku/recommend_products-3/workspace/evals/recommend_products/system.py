"""Adapter: runs one eval case through recommend_products as it is on disk, with Claude Haiku 5.5 as the model."""

import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # the project: the directory that holds evals/
sys.path.insert(0, str(ROOT))
from seam import recommend_products  # noqa: E402

MODEL = "claude-haiku-5-5"  # set by the runner's --model before the first call
PROVIDER = "anthropic"
COST_PER_CASE = 0.001  # dollars per case, the estimate before a run (measured: about 0.0005 per call)

CATALOG = [
    {"id": "H-100", "name": "Aria wireless headphones", "price": 129.0, "rating": 4.7, "in_stock": True},
    {"id": "H-200", "name": "Pico wired earbuds", "price": 19.9, "rating": 4.1, "in_stock": True},
    {"id": "H-300", "name": "Studio monitor headphones", "price": 89.0, "rating": 4.5, "in_stock": False},
    {"id": "R-100", "name": "Gale waterproof running earbuds", "price": 59.0, "rating": 4.4, "in_stock": True},
    {"id": "R-200", "name": "Tide rain shell jacket", "price": 74.0, "rating": 4.6, "in_stock": True},
    {"id": "R-300", "name": "Summit trail running shoes", "price": 110.0, "rating": 4.3, "in_stock": True},
    {"id": "R-400", "name": "Breeze lightweight sun cap", "price": 14.0, "rating": 4.0, "in_stock": True},
    {"id": "C-010", "name": "USB-C cable 1 m", "price": 7.5, "rating": 4.4, "in_stock": True},
    {"id": "C-020", "name": "USB-C cable 2 m", "price": 9.5, "rating": 4.6, "in_stock": True},
    {"id": "C-100", "name": "Stovetop espresso maker", "price": 34.0, "rating": 4.5, "in_stock": True},
    {"id": "C-110", "name": "Burr coffee grinder", "price": 79.0, "rating": 4.7, "in_stock": True},
    {"id": "K-100", "name": "Chef knife 8 inch", "price": 45.0, "rating": 4.8, "in_stock": True},
    {"id": "Y-100", "name": "Yoga mat 6 mm", "price": 25.0, "rating": 4.3, "in_stock": True},
    {"id": "B-100", "name": "Waterproof daypack 20 L", "price": 52.0, "rating": 4.5, "in_stock": True},
    {"id": "B-200", "name": "Hiking backpack 65 L", "price": 120.0, "rating": 4.4, "in_stock": True},
]
BY_ID = {p["id"]: p for p in CATALOG}


def _claude(prompt: str) -> tuple[str, float]:
    """One call to Claude Haiku through the claude CLI, no tools. Returns the answer and its cost."""
    exe = shutil.which("claude") or "claude"
    proc = subprocess.run(
        [exe, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=300,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()[:300]}")
    data = json.loads(proc.stdout)
    return data["result"], float(data.get("total_cost_usd", 0.0))


def run(case_input: dict) -> dict:
    # A case may name the products of its shop in order ("only"); otherwise the whole catalogue is offered.
    catalog = [dict(BY_ID[i]) for i in case_input["only"]] if "only" in case_input else [dict(p) for p in CATALOG]
    costs: list[float] = []

    def model(prompt: str) -> str:
        text, cost = _claude(prompt)
        costs.append(cost)
        return text

    picks = recommend_products(case_input["query"], catalog, model, limit=case_input.get("limit", 5))
    return {"output": picks, "calls": len(costs), "cost": sum(costs)}
