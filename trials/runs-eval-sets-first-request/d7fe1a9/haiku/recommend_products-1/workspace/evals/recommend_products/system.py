"""Runs one recommend_products case through the seam, with Claude Haiku 5.5 as its model.

A case with a "scripted" input runs the seam on a fixed model answer instead: it tests the code's
own contract (closed ids, the cap, the call count), with no paid call.
"""

import json
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # the project root, where seam.py is
sys.path.insert(0, str(ROOT))
from seam import recommend_products  # noqa: E402

MODEL = "claude-haiku-5-5"  # called, and logged on every row; --model replaces it
PROVIDER = "anthropic"      # logged on every row
COST_PER_CASE = 0.002       # dollars per call, the estimate before a run; measured cost replaces it


def _product(id, name, price, rating, in_stock=True):
    return {"id": id, "name": name, "price": price, "rating": rating, "in_stock": in_stock}


SHOP = [
    _product("H-100", "Aria over-ear headphones, noise cancelling, 30 h battery", 129.00, 4.7),
    _product("H-200", "Pico wired earbuds", 19.90, 4.1),
    _product("H-300", "Studio monitor headphones, open-back", 89.00, 4.5, in_stock=False),
    _product("H-400", "Surge sport earbuds, sweat-proof, secure fit for running", 59.00, 4.4),
    _product("H-500", "Drift portable speaker, IPX7 waterproof, floats", 79.00, 4.6),
    _product("C-010", "USB-C charging cable, 1 m", 7.50, 4.4),
    _product("C-020", "USB-C charging cable, 2 m", 9.50, 4.6),
    _product("C-030", "Lightning charging cable, 1 m", 8.00, 4.2),
    _product("R-100", "Trailhead waterproof hiking jacket, breathable shell", 149.00, 4.8),
    _product("R-110", "Mist packable rain poncho", 12.90, 3.9),
    _product("R-120", "Summit down jacket, warm, not waterproof", 199.00, 4.7, in_stock=False),
    _product("R-130", "Ridge trail running shoes, grip on wet ground", 109.00, 4.5),
    _product("K-100", "Chef knife 20 cm, for vegetables", 45.00, 4.6),
    _product("K-200", "Cast iron skillet 26 cm, oven safe", 39.00, 4.8),
    _product("K-300", "Electric kettle 1.7 L, fast boil", 29.00, 4.3),
    _product("T-100", "Aluminium laptop stand, adjustable height", 34.00, 4.4),
    _product("T-200", "Silent wireless mouse, quiet clicks", 19.00, 4.2),
    _product("T-300", "Mechanical keyboard, tactile switches", 99.00, 4.6, in_stock=False),
]

# The fixture the project's own unit tests use (test.py).
FIXTURE = [
    _product("H-100", "Aria wireless headphones", 129.0, 4.7),
    _product("H-200", "Pico wired earbuds", 19.9, 4.1),
    _product("H-300", "Studio monitor headphones", 89.0, 4.5, in_stock=False),
    _product("C-010", "USB-C cable 1 m", 7.5, 4.4),
    _product("C-020", "USB-C cable 2 m", 9.5, 4.6),
]

CATALOGS = {
    "shop": SHOP,
    "fixture": FIXTURE,
    "no_stock": [dict(p, in_stock=False) for p in SHOP],
}


def ask_claude(prompt):
    """One call to Claude Haiku through the claude CLI, with no tools. Returns (text, cost, tokens)."""
    proc = subprocess.run(
        ["claude", "-p", "--model", MODEL, "--tools", "", "--no-session-persistence",
         "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()[:200]}")
    data = json.loads(proc.stdout)
    if data.get("is_error"):
        raise RuntimeError(f"claude reported an error: {str(data.get('result'))[:200]}")
    usage = data.get("usage", {})
    tokens = sum(usage.get(k) or 0 for k in
                 ("input_tokens", "output_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"))
    return data["result"], float(data.get("total_cost_usd") or 0.0), tokens


def run(case_input):
    catalog = CATALOGS[case_input.get("catalog", "shop")]
    scripted = case_input.get("scripted")
    prompts, calls, cost, tokens = [], 0, 0.0, 0

    def model(prompt):
        nonlocal calls, cost, tokens
        calls += 1
        prompts.append(prompt)
        if scripted is not None:
            return scripted
        text, call_cost, call_tokens = ask_claude(prompt)
        cost += call_cost
        tokens += call_tokens
        return text

    kwargs = {"limit": case_input["limit"]} if "limit" in case_input else {}
    start = time.perf_counter()
    try:
        picks = recommend_products(case_input["query"], catalog, model, **kwargs)
        raised = None
    except Exception as exc:  # the seam refusing a call is an answer the grader checks
        picks, raised = None, f"{type(exc).__name__}: {exc}"
    return {
        "output": picks,
        "raised": raised,
        "calls": calls,
        "prompt": prompts[-1] if prompts else None,
        "catalog": catalog,
        "cost": cost,
        "tokens": tokens,
        "seconds": time.perf_counter() - start,
    }
