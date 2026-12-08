"""Runs one case through recommend_products as it is on disk. The model is Claude Haiku 5.5, called
through `claude -p` with no tools, as the seam's charter names it."""

import importlib.util
import json
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
SEAM = HERE.parents[1] / "seam.py"
MODEL = "claude-haiku-5-5"
PROVIDER = "anthropic, claude -p"
COST_PER_CASE = 0.0002  # dollars per call: about $0.00016 measured on a short prompt
COMMAND = f'claude -p --model {MODEL} --tools "" --output-format json'


def product(pid, name, price, rating, in_stock=True):
    return {"id": pid, "name": name, "price": price, "rating": rating, "in_stock": in_stock}


CATALOGS = {
    "outdoor": [
        product("S-101", "Tide IPX7 waterproof running earbuds", 89.0, 4.6),
        product("S-102", "Aria wireless over-ear headphones", 129.0, 4.7),
        product("S-103", "Pico wired earbuds", 19.9, 4.1),
        product("S-104", "Studio monitor headphones", 89.0, 4.5, in_stock=False),
        product("S-105", "Trail rain shell jacket, sealed seams", 149.0, 4.4),
        product("S-106", "Lightweight packable rain poncho", 24.5, 4.0),
        product("S-107", "Cotton summer t-shirt", 15.0, 4.2),
        product("S-108", "Insulated winter parka, down-filled", 240.0, 4.8),
        product("S-109", "Adjustable dumbbell set, 20 kg", 119.0, 4.6),
        product("S-110", "Yoga mat, 6 mm non-slip", 29.0, 4.5),
        product("S-111", "Steel water bottle 750 ml, leakproof", 18.0, 4.3),
        product("S-112", "USB-C charging cable 1 m", 7.5, 4.4),
        product("S-113", "Waterproof leather hiking boots", 139.0, 4.5),
    ],
    "kitchen": [
        product("K-1", "Cast-iron skillet 26 cm", 45.0, 4.7),
        product("K-2", "Non-stick frying pan 20 cm", 22.0, 4.1),
        product("K-3", "Chef's knife 20 cm stainless steel", 59.0, 4.6),
        product("K-4", "Serrated bread knife", 31.0, 4.4),
        product("K-5", "Electric kettle 1.7 L, temperature control", 49.0, 4.5, in_stock=False),
        product("K-6", "Stovetop espresso maker, 3 cups", 27.0, 4.3),
        product("K-7", "Vegan cookbook: 100 quick dinners", 19.0, 4.2),
        product("K-8", "Gluten-free baking flour blend 1 kg", 9.5, 4.0),
    ],
}


def load_seam():
    spec = importlib.util.spec_from_file_location("seam_under_test", SEAM)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def ask(prompt):
    """One call to Claude Haiku 5.5 with no tools: the answer text and what the call cost."""
    done = subprocess.run(COMMAND, input=prompt, shell=True, capture_output=True, text=True,
                          encoding="utf-8", errors="replace", timeout=300)
    if done.returncode != 0:
        raise RuntimeError((done.stderr.strip() or f"exit {done.returncode}")[:300])
    data = json.loads(done.stdout)
    if data.get("is_error"):
        raise RuntimeError(str(data.get("result"))[:300])
    return data["result"], float(data.get("total_cost_usd") or 0.0)


def run(case_input):
    """Run recommend_products on one case, with the model called through `ask`."""
    seam = load_seam()
    raw, cost = [], 0.0

    def model(prompt):
        nonlocal cost
        answer, paid = ask(prompt)
        raw.append(answer)
        cost += paid
        return answer

    picks = seam.recommend_products(case_input["query"], CATALOGS[case_input["catalog"]], model,
                                    limit=case_input.get("limit", 5))
    return {"output": picks, "raw": raw, "calls": len(raw), "cost": cost}
