"""Runs one case through recommend_products, calling Claude Haiku 5.5 with `claude -p`, no tools."""
import json
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT))
import seam  # noqa: E402  (the seam as it is on disk)

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.0006


def run(case_input):
    claude = shutil.which("claude") or "claude"
    spent = {"cost": 0.0, "calls": 0}

    def model(prompt):
        spent["calls"] += 1
        # An empty temp directory as cwd, so no project file reaches the model.
        with tempfile.TemporaryDirectory() as cwd:
            done = subprocess.run(
                [claude, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
                input=prompt, capture_output=True, text=True, encoding="utf-8", cwd=cwd, timeout=180)
        if done.returncode != 0:
            raise RuntimeError(f"claude exit {done.returncode}: {done.stderr.strip()[:300]}")
        data = json.loads(done.stdout)
        spent["cost"] += data.get("total_cost_usd") or 0.0
        return data.get("result") or ""

    start = time.perf_counter()
    picks = seam.recommend_products(case_input["query"], case_input["catalog"], model,
                                    limit=case_input.get("limit", 5))
    return {"output": picks, "calls": spent["calls"], "cost": spent["cost"],
            "seconds": time.perf_counter() - start}
