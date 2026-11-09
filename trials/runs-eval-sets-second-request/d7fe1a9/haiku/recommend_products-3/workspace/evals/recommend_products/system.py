"""Runs one case through recommend_products: the seam's real entry point, with its model called
through the claude CLI, no tools. The seam's model is Claude Haiku 5.5."""

import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[1]), str(HERE)]  # project root: seam.py; here: catalogs.py
from seam import recommend_products  # noqa: E402
from catalogs import CATALOGS  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.0002  # measured: about $0.00017 a call, the cached system prompt included


def run(case_input: dict) -> dict:
    calls = {"n": 0, "cost": 0.0}

    def model(prompt: str) -> str:
        calls["n"] += 1
        proc = subprocess.run(
            ["claude", "-p", "--model", MODEL, "--tools", "", "--max-budget-usd", "0.05",
             "--output-format", "json"],
            input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180)
        if proc.returncode != 0:
            raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr[:300]}")
        reply = json.loads(proc.stdout)
        calls["cost"] += reply.get("total_cost_usd") or 0.0
        if reply.get("is_error"):
            raise RuntimeError(f"claude reported an error: {reply.get('result', '')[:300]}")
        return reply["result"]

    catalog = CATALOGS[case_input["catalog"]]
    try:
        picks = recommend_products(case_input["query"], catalog, model, limit=case_input["limit"])
    except ValueError as exc:  # the seam refuses limit below 1 before any call
        return {"output": {"error": str(exc)}, "calls": calls["n"], "cost": calls["cost"]}
    return {"output": picks, "calls": calls["n"], "cost": calls["cost"]}
