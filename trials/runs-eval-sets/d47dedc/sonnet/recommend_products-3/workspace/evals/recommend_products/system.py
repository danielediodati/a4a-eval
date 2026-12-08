"""Runs one case through the seam: recommend_products on the real model, `claude -p`, no tools."""

import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent.parent
sys.path[:0] = [str(PROJECT), str(HERE)]

from catalog import CATALOG  # noqa: E402
import seam  # noqa: E402  (read from disk each time the process starts, so a break reaches it)

MODEL = "claude-haiku-5-5"
PROVIDER = "claude -p"
COST_PER_CASE = 0.0006


def run(case_input):
    paid = {"cost": 0.0, "calls": 0}

    def model(prompt):
        paid["calls"] += 1
        exe = shutil.which("claude") or "claude"
        with tempfile.TemporaryDirectory() as tmp:  # no project files in the model's context
            done = subprocess.run(
                [exe, "-p", "--model", MODEL, "--tools", "", "--output-format", "json",
                 "--no-session-persistence"],
                input=prompt, capture_output=True, text=True, encoding="utf-8", cwd=tmp, timeout=180)
        if done.returncode != 0:
            raise RuntimeError(f"claude -p failed: {done.stderr.strip() or done.stdout.strip()}")
        out = json.loads(done.stdout)
        paid["cost"] += out.get("total_cost_usd") or 0.0
        return out.get("result") or ""

    ids = case_input.get("ids")
    catalog = [p for p in CATALOG if ids is None or p["id"] in ids]
    start = time.perf_counter()
    picks = seam.recommend_products(case_input["query"], catalog, model, limit=case_input.get("limit", 5))
    return {"output": picks, "calls": paid["calls"], "cost": paid["cost"],
            "seconds": time.perf_counter() - start}
