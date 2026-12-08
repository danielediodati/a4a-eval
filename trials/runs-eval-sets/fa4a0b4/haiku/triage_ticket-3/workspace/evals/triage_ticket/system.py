"""Runs one ticket through the seam as it is on disk: seam.py's triage_ticket, with the model
called through the Claude Code CLI (claude -p, Claude Haiku 5.5, no tools).

The seam is read from disk on every run, so a break written into seam.py reaches it.
"""

import importlib.util
import json
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # the project: the directory holding evals/
MODEL = "claude-haiku-5-5"
PROVIDER = "anthropic (claude -p, no tools)"
COST_PER_CASE = 0.0002  # dollars per call, measured on this model: the estimate before a run
TIMEOUT_SECONDS = 180


def _seam():
    spec = importlib.util.spec_from_file_location("seam_under_test", ROOT / "seam.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _claude(prompt):
    """One call to the model. Returns (answer text, dollars it cost)."""
    exe = shutil.which("claude") or "claude"
    done = subprocess.run(
        [exe, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=TIMEOUT_SECONDS,
    )
    if done.returncode != 0:
        raise RuntimeError(f"claude exited {done.returncode}: {done.stderr.strip()[:300]}")
    reply = json.loads(done.stdout)
    if reply.get("is_error"):
        raise RuntimeError(f"claude reported an error: {str(reply.get('result'))[:300]}")
    return reply["result"], float(reply.get("total_cost_usd") or 0.0)


def run(case_input):
    cost = [0.0]
    calls = [0]

    def model(prompt):
        text, paid = _claude(prompt)
        cost[0] += paid
        calls[0] += 1
        return text

    output = _seam().triage_ticket(dict(case_input), model)
    return {"output": output, "calls": calls[0], "cost": cost[0]}
