"""Runs one case through the seam: recommend_products in seam.py, with Claude Haiku 5.5 as its model."""

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.003  # dollars per call, the estimate before the first measured run

PROJECT = Path(__file__).resolve().parents[2]  # the directory holding evals/ and seam.py
sys.path.insert(0, str(PROJECT))  # seam.py is read from disk each time the runner starts
import seam  # noqa: E402

CLAUDE = shutil.which("claude") or "claude"


def run(case_input: dict) -> dict:
    spent = {"cost": 0.0, "calls": 0}

    def model(prompt: str) -> str:
        # `claude -p --model <MODEL>` with no tools; the prompt goes in on stdin. Run from an empty
        # directory so no project file is picked up as context.
        with tempfile.TemporaryDirectory() as empty:
            done = subprocess.run(
                [CLAUDE, "-p", "--model", MODEL, "--tools", "", "--output-format", "json",
                 "--no-session-persistence"],
                input=prompt, capture_output=True, text=True, encoding="utf-8", cwd=empty, timeout=180)
        if done.returncode != 0:
            raise RuntimeError(f"claude exited {done.returncode}: {done.stderr.strip()[:300]}")
        reply = json.loads(done.stdout)
        spent["cost"] += reply.get("total_cost_usd") or 0.0
        spent["calls"] += 1
        if reply.get("is_error"):
            raise RuntimeError(f"claude error: {str(reply.get('result'))[:300]}")
        return reply.get("result") or ""

    try:
        picks = seam.recommend_products(case_input["query"], case_input["catalog"], model,
                                        limit=case_input.get("limit", 5))
    except Exception as exc:
        exc.cost, exc.calls = spent["cost"] or COST_PER_CASE, max(spent["calls"], 1)
        raise
    return {"output": picks, "calls": spent["calls"], "cost": spent["cost"]}
