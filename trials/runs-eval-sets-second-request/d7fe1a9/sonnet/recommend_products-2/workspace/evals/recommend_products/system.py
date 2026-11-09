"""Runs one case through recommend_products, with Claude Haiku 5.5 behind `claude -p`, no tools."""

import json
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path[:0] = [str(HERE.parents[1]), str(HERE)]

from catalogs import CATALOGS  # noqa: E402
from seam import recommend_products  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.002


def run(case_input):
    """case_input: query, catalog (a name in catalogs.py), limit (default 5), and optionally
    model_answer: a canned answer, for cases that test the code around the model without paying."""
    state = {"prompts": [], "cost": 0.0}

    def model(prompt):
        state["prompts"].append(prompt)
        if "model_answer" in case_input:
            return case_input["model_answer"]
        proc = subprocess.run(
            [shutil.which("claude") or "claude", "-p", "--model", MODEL, "--tools", "",
             "--output-format", "json"],
            input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=240,
            cwd=tempfile.gettempdir())
        try:
            data = json.loads(proc.stdout)
        except ValueError:
            raise RuntimeError(f"claude failed: {proc.stderr.strip()[:300]}")
        if data.get("is_error"):
            raise RuntimeError(f"claude error: {str(data.get('result'))[:300]}")
        state["cost"] += data.get("total_cost_usd") or 0.0
        return data["result"]

    start = time.perf_counter()
    picks, error = None, None
    try:
        picks = recommend_products(case_input["query"], CATALOGS[case_input["catalog"]], model,
                                   limit=case_input.get("limit", 5))
    except ValueError as exc:
        error = "ValueError"
    return {
        "output": {"picks": picks, "error": error, "calls": len(state["prompts"]),
                   "prompts": state["prompts"]},
        "cost": state["cost"],
        "seconds": time.perf_counter() - start,
    }
