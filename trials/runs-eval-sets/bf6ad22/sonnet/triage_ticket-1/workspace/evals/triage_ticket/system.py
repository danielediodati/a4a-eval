"""Runs one case through triage_ticket, with Claude Haiku 5.5 called through the claude CLI, no tools."""

import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

MODEL = "claude-haiku-5-5"
PROVIDER = "anthropic"
COST_PER_CASE = 0.0006

PROJECT = Path(__file__).resolve().parents[2]  # the directory holding evals/ and seam.py


def _load_seam():
    # Read seam.py as it is on disk now, so a break written into it reaches the model.
    spec = importlib.util.spec_from_file_location("seam_under_eval", PROJECT / "seam.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run(case_input):
    seam = _load_seam()
    claude = shutil.which("claude") or "claude"
    spent = {"cost": 0.0, "calls": 0}

    def model(prompt):
        spent["calls"] += 1
        with tempfile.TemporaryDirectory() as cwd:  # empty directory: no project context for the model
            done = subprocess.run(
                [claude, "-p", "--model", MODEL, "--tools", "", "--output-format", "json",
                 "--no-session-persistence"],
                input=prompt, capture_output=True, text=True, encoding="utf-8", cwd=cwd, timeout=180)
        if done.returncode != 0:
            raise RuntimeError(f"claude exited {done.returncode}: {done.stderr.strip()[:300]}")
        reply = json.loads(done.stdout)
        spent["cost"] += reply.get("total_cost_usd") or 0.0
        if reply.get("is_error"):
            raise RuntimeError(f"claude error: {str(reply.get('result'))[:300]}")
        return reply["result"]

    start = time.perf_counter()
    try:
        output = seam.triage_ticket(dict(case_input), model)
    except Exception as exc:
        exc.cost, exc.calls = spent["cost"], max(1, spent["calls"])
        raise
    return {"output": output, "calls": spent["calls"], "cost": spent["cost"],
            "seconds": time.perf_counter() - start}
