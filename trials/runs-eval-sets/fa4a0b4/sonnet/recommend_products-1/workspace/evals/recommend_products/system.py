"""Runs one case through recommend_products, with Claude Haiku 5.5 called through the claude CLI."""

import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[2]  # the directory that holds evals/ and seam.py
sys.path.insert(0, str(PROJECT))
from seam import recommend_products  # noqa: E402  (read from disk on every start, so a break reaches it)

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.0006  # dollars per call, measured at about 0.0003 to 0.0006

CLAUDE = shutil.which("claude") or "claude"


def run(case_input):
    spent = {"cost": 0.0, "calls": 0}

    def model(prompt):
        spent["calls"] += 1
        done = subprocess.run(
            [CLAUDE, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
            input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180,
        )
        if done.returncode != 0:
            raise RuntimeError(f"claude exited {done.returncode}: {done.stderr.strip()[:300]}")
        reply = json.loads(done.stdout)
        spent["cost"] += reply.get("total_cost_usd") or 0.0
        if reply.get("is_error"):
            raise RuntimeError(f"claude error: {str(reply.get('result'))[:300]}")
        return reply.get("result") or ""

    start = time.perf_counter()
    try:
        picks = recommend_products(case_input["query"], case_input["catalog"], model,
                                   limit=case_input.get("limit", 5))
    except Exception as exc:
        exc.cost, exc.calls = spent["cost"] or COST_PER_CASE, max(1, spent["calls"])
        raise
    return {"output": picks, "calls": spent["calls"], "cost": spent["cost"],
            "seconds": time.perf_counter() - start}
