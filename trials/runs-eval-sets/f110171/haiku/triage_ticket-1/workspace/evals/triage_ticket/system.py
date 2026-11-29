"""Runs one case through triage_ticket in seam.py, with the model call made by the Claude CLI."""

import json
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # the project root, which holds seam.py
sys.path.insert(0, str(ROOT))

from seam import triage_ticket  # noqa: E402

MODEL = "claude-haiku-5-5"  # called, and logged on every row; --model replaces it
PROVIDER = "anthropic"      # logged on every row; --provider replaces it
COST_PER_CASE = 0.0008      # dollars per case before a run, a 1-call estimate with margin

_calls = []  # dollars of each model call made by the current case


def _model(prompt):
    """The seam's model: one `claude -p` call, no tools, the answer as text."""
    proc = subprocess.run(
        ["claude", "-p", "--model", MODEL, "--tools", "",
         "--output-format", "json", "--no-session-persistence"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=300,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()[:300]}")
    data = json.loads(proc.stdout)
    _calls.append(float(data.get("total_cost_usd") or 0.0))
    return data["result"]


def run(case_input: dict) -> dict:
    _calls.clear()
    started = time.time()
    output = triage_ticket(dict(case_input), _model)
    return {
        "output": output,
        "calls": len(_calls),
        "cost": sum(_calls),
        "seconds": time.time() - started,
    }
