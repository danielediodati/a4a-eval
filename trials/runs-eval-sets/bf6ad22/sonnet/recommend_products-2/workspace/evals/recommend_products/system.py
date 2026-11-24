"""Runs one case through recommend_products, with Claude Haiku 5.5 as the seam's model.

The model is called as `claude -p --model claude-haiku-5-5` with no tools. The seam's code is
imported from the project directory, as it is on disk when the process starts.
"""

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.0006  # dollars per call, measured at about 0.0003 to 0.0006

PROJECT = Path(__file__).resolve().parents[2]  # the directory that holds seam.py and evals/
sys.path.insert(0, str(PROJECT))
from seam import recommend_products  # noqa: E402

CLAUDE = shutil.which("claude") or "claude"


def run(case_input: dict) -> dict:
    paid = {"cost": 0.0, "calls": 0}

    def model(prompt: str) -> str:
        # Run from an empty directory, so no project file or CLAUDE.md reaches the model.
        with tempfile.TemporaryDirectory() as empty:
            done = subprocess.run(
                [CLAUDE, "-p", "--model", MODEL, "--tools", "", "--output-format", "json",
                 "--no-session-persistence"],
                input=prompt, capture_output=True, text=True, encoding="utf-8", cwd=empty, timeout=180)
        if done.returncode != 0:
            raise RuntimeError(f"claude exited {done.returncode}: {done.stderr.strip()[:300]}")
        reply = json.loads(done.stdout)
        paid["cost"] += reply.get("total_cost_usd") or 0.0
        paid["calls"] += 1
        if reply.get("is_error"):
            raise RuntimeError(f"claude error: {str(reply.get('result'))[:300]}")
        return reply["result"]

    picks = recommend_products(case_input["query"], case_input["catalog"], model,
                               limit=case_input.get("limit", 5))
    return {"output": picks, "calls": paid["calls"], "cost": paid["cost"]}
