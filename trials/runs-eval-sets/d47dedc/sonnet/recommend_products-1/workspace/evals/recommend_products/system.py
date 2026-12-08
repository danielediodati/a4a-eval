"""Adapter: runs one case through recommend_products, the model being `claude -p` on Haiku 5.5, no tools."""

import shutil
import subprocess
import sys
import tempfile
import time
import json
from pathlib import Path

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.002  # dollars per call, an estimate until a run measures it

PROJECT = Path(__file__).resolve().parents[2]  # the directory holding evals/ and seam.py


def _p(id, name, price, rating, in_stock=True):
    return {"id": id, "name": name, "price": price, "rating": rating, "in_stock": in_stock}


# One shop catalogue for every case. Ratings and prices are set so that the best product for a search is
# often neither the best rated nor the cheapest.
CATALOG = [
    _p("A-101", "TrailBeat IPX7 waterproof sport earbuds", 59.90, 4.0),
    _p("A-102", "Aria wireless over-ear headphones, studio sound", 129.00, 4.8),
    _p("A-103", "Pico wired earbuds", 19.90, 4.5),
    _p("A-104", "QuietCore ANC over-ear headphones", 249.00, 4.7),
    _p("A-105", "Lumo Bluetooth speaker, IP67 waterproof", 79.00, 4.3),
    _p("A-106", "BassBox desktop speakers", 45.00, 4.6),
    _p("A-107", "Storm waterproof sport earphones", 49.00, 4.4, False),
    _p("T-201", "USB-C cable 1 m", 7.50, 4.4),
    _p("T-202", "USB-C cable 2 m, braided", 12.50, 4.6),
    _p("T-203", "Lightning cable 1 m", 14.00, 4.2),
    _p("T-204", "65W USB-C laptop charger", 39.00, 4.5),
    _p("T-205", "Power bank 20,000 mAh", 34.00, 4.1),
    _p("R-301", "Stormline waterproof running jacket", 89.00, 4.2),
    _p("R-302", "Cloudstep road running shoes", 119.00, 4.6),
    _p("R-303", "Ridge GTX waterproof trail shoes", 139.00, 4.1),
    _p("R-304", "Cotton crew socks, 3-pack", 9.90, 4.8),
    _p("R-305", "Reflective running vest with LED lights", 24.00, 4.0),
    _p("R-306", "Hydration belt with two bottles", 29.00, 3.9),
    _p("K-401", "Cast iron skillet 26 cm", 42.00, 4.7),
    _p("K-402", "Non-stick frying pan 24 cm", 25.00, 4.2),
    _p("K-403", "Chef's knife 20 cm", 55.00, 4.8),
    _p("K-404", "Bamboo cutting board", 18.00, 4.4),
    _p("K-405", "Stovetop espresso maker, 6 cups", 28.00, 4.5),
    _p("K-406", "Electric kettle 1.7 L", 31.00, 4.6),
    _p("H-501", "Memory foam pillow", 35.00, 4.3),
    _p("H-502", "Blackout curtains 140x240 cm", 38.00, 4.1),
    _p("H-503", "Sunrise wake-up light alarm clock", 49.00, 4.0),
    _p("H-504", "Weighted blanket 7 kg", 79.00, 4.4),
    _p("H-505", "White noise machine", 26.00, 4.2),
    _p("G-601", "Wooden train set, 50 pieces", 45.00, 4.7),
    _p("G-602", "Watercolour paint set, 24 colours", 16.00, 4.5),
    _p("G-603", "Beginner chess set, folding board", 22.00, 4.6),
    _p("G-604", "Picture book: The Sleepy Bear", 11.00, 4.9),
    _p("C-701", "2-person tent, waterproof", 99.00, 4.2),
    _p("C-702", "Sleeping bag, comfort -5 C", 69.00, 4.4),
    _p("C-703", "Rechargeable headlamp", 21.00, 4.5),
]


class Claude:
    """The seam's model: a callable from prompt to answer, adding up what its calls cost."""

    def __init__(self):
        self.calls = 0
        self.cost = 0.0
        self.tokens = 0

    def __call__(self, prompt):
        exe = shutil.which("claude")
        command = [exe, "-p", "--model", MODEL, "--tools", "", "--no-session-persistence",
                   "--disable-slash-commands", "--output-format", "json"]
        last = None
        for _ in range(2):  # a second try only when the CLI itself fails, never on what the model said
            self.calls += 1
            with tempfile.TemporaryDirectory() as cwd:  # no project context for the CLI to pick up
                done = subprocess.run(command, input=prompt, capture_output=True, text=True,
                                      encoding="utf-8", errors="replace", cwd=cwd, timeout=180)
            try:
                data = json.loads(done.stdout)
            except ValueError:
                last = done.stderr.strip() or done.stdout.strip() or f"exit {done.returncode}"
                continue
            self.cost += data.get("total_cost_usd") or 0.0
            usage = data.get("usage") or {}
            self.tokens += sum(usage.get(k) or 0 for k in
                               ("input_tokens", "cache_creation_input_tokens",
                                "cache_read_input_tokens", "output_tokens"))
            if data.get("is_error"):
                last = str(data.get("result"))
                continue
            return data.get("result") or ""
        raise RuntimeError(f"claude -p failed: {last}")


def run(case_input):
    sys.path.insert(0, str(PROJECT))
    from seam import recommend_products

    model = Claude()
    start = time.perf_counter()
    try:
        picks = recommend_products(case_input["query"], CATALOG, model, limit=case_input.get("limit", 5))
    except Exception as exc:
        exc.cost, exc.calls = model.cost, model.calls
        raise
    return {"output": picks, "calls": model.calls, "cost": model.cost, "tokens": model.tokens,
            "seconds": time.perf_counter() - start}
