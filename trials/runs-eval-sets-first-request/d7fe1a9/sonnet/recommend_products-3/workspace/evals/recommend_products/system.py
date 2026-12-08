"""Runs one case through recommend_products, with Claude Haiku 5.5 as the model (no tools)."""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from seam import recommend_products  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.0006


def run(case_input):
    calls = {"prompts": [], "cost": 0.0}

    def model(prompt):
        calls["prompts"].append(prompt)
        if "fake" in case_input:  # a scripted answer: the mechanical steps, free
            return case_input["fake"]
        proc = subprocess.run(
            ["claude", "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
            input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180)
        data = json.loads(proc.stdout)
        calls["cost"] += data.get("total_cost_usd") or 0.0
        return data.get("result") or ""

    out = {"result": None, "error": None}
    try:
        out["result"] = recommend_products(case_input["query"], case_input["catalog"], model,
                                           limit=case_input["limit"])
    except Exception as exc:
        out["error"] = type(exc).__name__
    out["prompts"] = calls["prompts"]
    return {"output": out, "cost": calls["cost"]}
