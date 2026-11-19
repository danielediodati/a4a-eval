"""Adapter: runs one case through recommend_products in seam.py, the model being Claude Haiku 5.5
called with `claude -p`, no tools."""

import importlib.util
import json
import shutil
import subprocess
import threading
import time
from pathlib import Path

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.0005

SEAM_FILE = Path(__file__).resolve().parents[2] / "seam.py"

# A shop's products. A case names the ids of the catalogue it runs on.
_POOL = [
    ("A1", "Trailbeat IPX7 waterproof sport earbuds", 59.00, 4.2, True),
    ("A2", "Aria wireless noise-cancelling headphones", 129.00, 4.8, True),
    ("A3", "Pico wired earbuds", 19.90, 4.6, True),
    ("A4", "Studio monitor headphones, wired, flat response", 89.00, 4.5, False),
    ("A5", "Openair bone-conduction running headphones, IP67 sweatproof", 99.00, 4.0, True),
    ("A6", "Junior kids' headphones, volume limited to 85 dB", 24.90, 4.3, True),
    ("A7", "Boomtube portable Bluetooth speaker, waterproof", 39.00, 4.4, True),
    ("K1", "Cast-iron skillet 26 cm", 34.00, 4.7, True),
    ("K2", "Nonstick frying pan 24 cm", 19.00, 3.9, True),
    ("K3", "Stainless steel stockpot 5 qt", 45.00, 4.5, True),
    ("K4", "Chef's knife 20 cm", 59.00, 4.8, True),
    ("K5", "Portable single induction hob", 49.00, 4.2, True),
    ("K6", "Immersion blender 600 W", 35.00, 4.4, True),
    ("O1", "Two-person backpacking tent, 1.9 kg", 189.00, 4.6, True),
    ("O2", "Packable waterproof rain jacket", 79.00, 4.1, True),
    ("O3", "Down sleeping bag rated to -10 C", 149.00, 4.7, True),
    ("O4", "Lightweight cotton summer sleeping liner", 25.00, 4.0, True),
    ("O5", "Carbon trekking poles, pair", 55.00, 4.3, True),
    ("O6", "Rechargeable head torch, 300 lumens", 22.00, 4.5, True),
    ("H1", "Ergonomic mesh office chair", 159.00, 4.3, True),
    ("H2", "Standing desk converter", 119.00, 4.0, True),
    ("H3", "Blue-light blocking glasses", 18.00, 3.8, True),
    ("H4", "LED desk lamp with dimmer", 29.00, 4.6, True),
    ("H5", "Wireless vertical ergonomic mouse", 39.00, 4.2, True),
    ("H6", "USB-C cable 2 m", 9.50, 4.6, True),
    ("H7", "USB-C cable 1 m", 7.50, 4.4, True),
    ("H8", "Laptop sleeve 13-inch", 22.00, 4.5, True),
    ("P1", "No-pull dog harness, reflective, size M", 27.00, 4.5, True),
    ("P2", "Cat scratching post", 42.00, 4.3, True),
    ("P3", "Baby bottle warmer", 30.00, 4.1, False),
    ("P4", "Wooden building blocks, 50 pieces, ages 3+", 24.00, 4.8, True),
]
POOL = {i: {"id": i, "name": n, "price": p, "rating": r, "in_stock": s} for i, n, p, r, s in _POOL}

_local = threading.local()


def _claude(prompt):
    """The seam's model: one `claude -p` call, no tools; its cost is noted for the runner."""
    done = subprocess.run(
        [shutil.which("claude") or "claude", "-p", "--model", MODEL, "--tools", "",
         "--output-format", "json", "--no-session-persistence"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180)
    if done.returncode != 0:
        raise RuntimeError(f"claude exited {done.returncode}: {done.stderr.strip()[:300]}")
    data = json.loads(done.stdout)
    if data.get("is_error"):
        raise RuntimeError(f"claude error: {str(data.get('result'))[:300]}")
    _local.cost = _local.cost + (data.get("total_cost_usd") or 0.0)
    _local.calls += 1
    return data["result"]


def _seam():
    spec = importlib.util.spec_from_file_location("seam_under_eval", SEAM_FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run(case_input):
    seam = _seam()
    catalog = [dict(POOL[i]) for i in case_input["catalog"]]
    _local.cost, _local.calls = 0.0, 0
    start = time.perf_counter()
    picks = seam.recommend_products(case_input["query"], catalog, _claude, limit=case_input.get("limit", 5))
    return {"output": picks, "calls": _local.calls, "cost": _local.cost,
            "seconds": time.perf_counter() - start}
