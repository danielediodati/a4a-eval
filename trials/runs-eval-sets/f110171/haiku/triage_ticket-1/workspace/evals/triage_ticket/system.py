"""Runs one ticket through the seam as it is: triage_ticket, on claude -p with no tools."""

import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # the project, which holds seam.py
sys.path.insert(0, str(ROOT))
from seam import triage_ticket  # noqa: E402

MODEL = "claude-haiku-5-5"  # --model replaces it before the first call
PROVIDER = "anthropic"
COST_PER_CASE = 0.0003  # dollars per call, the estimate before a run; a call's real cost is measured


def _model(prompt):
    """The seam's model: one claude -p call, no tools. Its cost is recorded on the call."""
    claude = shutil.which("claude")
    if claude is None:
        raise RuntimeError("claude is not on PATH")
    proc = subprocess.run(
        [claude, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=300,
    )
    try:
        reply = json.loads(proc.stdout)
    except json.JSONDecodeError:
        raise RuntimeError(f"claude printed no JSON (exit {proc.returncode}): {proc.stderr[:300]}")
    if proc.returncode != 0 or reply.get("is_error"):
        raise RuntimeError(f"claude failed: {reply.get('result') or proc.stderr[:300]}")
    _model.cost += float(reply.get("total_cost_usd") or 0.0)
    return reply["result"]


_model.cost = 0.0


def run(case_input):
    _model.cost = 0.0
    ticket = {
        "subject": case_input.get("subject", ""),
        "body": case_input.get("body", ""),
        "tier": case_input.get("tier", "free"),
    }
    output = triage_ticket(ticket, _model)
    return {"output": output, "calls": 1, "cost": _model.cost}
