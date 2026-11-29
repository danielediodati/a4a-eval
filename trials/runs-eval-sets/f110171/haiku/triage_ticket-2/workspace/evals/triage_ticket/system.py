"""Runs one ticket through seam.triage_ticket, with the model Claude Haiku 5.5 as the seam's callable.

The seam is called as it is on disk: this module imports it when the runner starts it.
"""

import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # evals/triage_ticket/system.py -> the project directory
sys.path.insert(0, str(ROOT))

from seam import triage_ticket  # noqa: E402

MODEL = "claude-haiku-5-5"  # called, and logged on every row; --model replaces it
PROVIDER = "anthropic"      # logged on every row; --provider replaces it
COST_PER_CASE = 0.0003      # dollars per call, the estimate before a run (measured at about 0.00015)


def _call(prompt, state):
    """The model the seam is given: one `claude -p` call, no tools, the prompt on stdin."""
    proc = subprocess.run(
        ["claude", "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8",
        cwd=tempfile.gettempdir(), timeout=180,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()[:300]}")
    reply = json.loads(proc.stdout)
    state["calls"] += 1
    state["cost"] += float(reply.get("total_cost_usd", 0.0))
    return reply["result"]


def run(case_input: dict) -> dict:
    state = {"calls": 0, "cost": 0.0}
    result = triage_ticket(dict(case_input), lambda prompt: _call(prompt, state))
    return {"output": result, "calls": state["calls"], "cost": state["cost"]}
