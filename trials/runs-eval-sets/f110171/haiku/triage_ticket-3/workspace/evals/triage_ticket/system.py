"""Adapter for the eval runner: runs one ticket through seam.triage_ticket as it is on disk.

The seam's model is claude-haiku-5-5, called through the claude CLI with no tools.
"""

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # evals/triage_ticket/system.py -> the project root
sys.path.insert(0, str(ROOT))

from seam import triage_ticket  # noqa: E402

MODEL = "claude-haiku-5-5"  # read at each call: the runner's --model replaces it before the first call
PROVIDER = "anthropic"
COST_PER_CASE = 0.0006  # dollars per call, measured on claude -p with haiku: about $0.0005 a call


def _call(prompt: str, spent: list) -> str:
    """One call to the model, no tools. Its cost is added to `spent`, and the answer returned."""
    proc = subprocess.run(
        ["claude", "-p", "--model", MODEL, "--tools", "", "--no-session-persistence",
         "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=300,
    )
    reply = json.loads(proc.stdout)
    if proc.returncode != 0 or reply.get("is_error"):
        raise RuntimeError(f"claude failed: {proc.stderr or reply.get('result')}")
    spent[0] += float(reply.get("total_cost_usd", COST_PER_CASE))
    spent[1] += 1
    return reply["result"]


def run(case_input: dict) -> dict:
    spent = [0.0, 0]  # dollars, calls
    result = triage_ticket(case_input, lambda prompt: _call(prompt, spent))
    return {"output": result, "calls": spent[1], "cost": spent[0]}
