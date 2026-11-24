"""Runs one case through triage_ticket, with Claude Haiku 5.5 called by `claude -p`, no tools."""

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

MODEL = "claude-haiku-5-5"
PROVIDER = "anthropic"
COST_PER_CASE = 0.0003

PROJECT = Path(__file__).resolve().parents[2]  # the directory holding evals/ and seam.py


def _seam():
    # Read from disk on every start of the runner, so a break written into seam.py reaches it.
    sys.path.insert(0, str(PROJECT))
    try:
        import seam
    finally:
        sys.path.remove(str(PROJECT))
    return seam


def run(case_input):
    seam = _seam()
    claude = shutil.which("claude") or "claude"
    spent = {"cost": 0.0, "calls": 0}

    def model(prompt):
        # A neutral working directory, so no project memory file reaches the model; no tools.
        with tempfile.TemporaryDirectory() as cwd:
            done = subprocess.run(
                [claude, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
                input=prompt, capture_output=True, text=True, encoding="utf-8", cwd=cwd, timeout=180)
        if done.returncode != 0:
            raise RuntimeError(f"claude exited {done.returncode}: {done.stderr.strip()[:300]}")
        reply = json.loads(done.stdout)
        spent["cost"] += reply.get("total_cost_usd") or 0.0
        spent["calls"] += 1
        if reply.get("is_error"):
            raise RuntimeError(f"claude error: {str(reply.get('result'))[:300]}")
        return reply.get("result") or ""

    output = seam.triage_ticket(dict(case_input), model)
    return {"output": output, "calls": spent["calls"], "cost": spent["cost"]}
