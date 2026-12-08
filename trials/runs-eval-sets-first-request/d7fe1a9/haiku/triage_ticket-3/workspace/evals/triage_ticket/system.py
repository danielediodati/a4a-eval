"""Adapter: runs one case through triage_ticket, its model being claude -p with Claude Haiku 5.5.

A case with an "answer" in its input is scripted: the seam gets that answer instead of a model call.
Scripted cases test the seam's mechanical steps (parsing, fallbacks, the enterprise raise, the
ValueError), which no model answer can reach on demand; they cost nothing and are tagged `scripted`.
"""

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # the project root, where seam.py is
sys.path.insert(0, str(ROOT))

from seam import triage_ticket  # noqa: E402

MODEL = "claude-haiku-5-5"  # called, and logged on every row; --model replaces it
PROVIDER = "anthropic"      # logged on every row; --provider replaces it
COST_PER_CASE = 0.01        # dollars per call, the estimate before a run; replaced by the measured cost after one
MAX_CALL_USD = 0.05         # a ceiling passed to claude on every call


def _claude(prompt):
    """One call to claude -p on MODEL, no tools. Returns the answer and what the call cost."""
    proc = subprocess.run(
        ["claude", "-p", "--model", MODEL, "--tools", "", "--output-format", "json",
         "--no-session-persistence", "--max-budget-usd", str(MAX_CALL_USD)],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=300,
    )
    reply = json.loads(proc.stdout)
    if proc.returncode != 0 or reply.get("is_error"):
        raise RuntimeError(f"claude exited {proc.returncode}: {reply.get('result') or proc.stderr.strip()}")
    return reply["result"], float(reply.get("total_cost_usd") or 0.0)


def run(case_input):
    ticket = case_input["ticket"]
    scripted = case_input.get("answer")
    seen = {"calls": 0, "prompt": None, "answer": None, "cost": 0.0}

    def model(prompt):
        seen["calls"] += 1
        seen["prompt"] = prompt
        if scripted is not None:
            seen["answer"] = scripted
            return scripted
        answer, cost = _claude(prompt)
        seen["answer"] = answer
        seen["cost"] += cost
        return answer

    error = None
    result = None
    try:
        result = triage_ticket(ticket, model)
    except ValueError:
        error = "ValueError"

    return {
        "output": {"result": result, "error": error, "calls": seen["calls"],
                   "prompt": seen["prompt"], "answer": seen["answer"]},
        "cost": seen["cost"],
    }
