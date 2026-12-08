"""Runs one case through recommend_products, the model being Claude Haiku 5.5 via `claude -p`, no tools."""

import importlib.util
import json
import shutil
import subprocess
import tempfile
from pathlib import Path

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.0005  # dollars per call (measured about 0.0002), until a run measures it

SEAM = Path(__file__).resolve().parents[2] / "seam.py"
CLAUDE = shutil.which("claude") or "claude"


def _load_seam():
    # Read the seam from disk on every run, so a break written into it reaches the call.
    spec = importlib.util.spec_from_file_location("seam_under_eval", SEAM)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run(case_input):
    seam = _load_seam()
    spent = {"cost": 0.0, "calls": 0, "answer": None}

    def model(prompt):
        # No tools; started in an empty directory so no project file is picked up.
        with tempfile.TemporaryDirectory() as cwd:
            done = subprocess.run(
                [CLAUDE, "-p", "--model", MODEL, "--tools", "", "--output-format", "json",
                 "--no-session-persistence"],
                input=prompt, capture_output=True, text=True, encoding="utf-8", cwd=cwd, timeout=240)
        spent["calls"] += 1
        if done.returncode != 0:
            raise RuntimeError(f"claude exit {done.returncode}: {done.stderr.strip()[:300]}")
        reply = json.loads(done.stdout)
        spent["cost"] += reply.get("total_cost_usd") or 0.0
        if reply.get("is_error"):
            raise RuntimeError(f"claude error: {str(reply.get('result'))[:300]}")
        spent["answer"] = reply["result"]
        return reply["result"]

    try:
        picks = seam.recommend_products(
            case_input["query"], case_input["catalog"], model, limit=case_input.get("limit", 5))
    except Exception as exc:
        exc.cost = spent["cost"] or COST_PER_CASE
        exc.calls = max(1, spent["calls"])
        raise
    return {"output": {"picks": picks, "answer": spent["answer"]},
            "calls": spent["calls"], "cost": spent["cost"] or COST_PER_CASE}
