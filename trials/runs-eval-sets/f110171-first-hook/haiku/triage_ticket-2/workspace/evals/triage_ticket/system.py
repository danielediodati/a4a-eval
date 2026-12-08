"""Runs one ticket through triage_ticket, with the seam's model called as `claude -p` on MODEL, no tools."""

import json
import os
import subprocess
import sys
import threading

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.abspath(os.path.join(HERE, "..", ".."))  # the directory holding seam.py and evals/
if PROJECT not in sys.path:
    sys.path.insert(0, PROJECT)

from seam import triage_ticket  # noqa: E402

MODEL = "claude-haiku-5-5"  # called, and logged on every row; --model replaces it
PROVIDER = "anthropic"      # logged on every row; --provider replaces it
COST_PER_CASE = 0.001       # dollars per call, the estimate before a run

_local = threading.local()  # the cost of the calls of the case running in this thread


def _call(prompt):
    """The seam's model: one `claude -p` call with no tools, the prompt on stdin."""
    done = subprocess.run(
        ["claude", "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180,
    )
    if done.returncode != 0:
        raise RuntimeError(done.stderr.strip() or f"claude exited {done.returncode}")
    reply = json.loads(done.stdout)
    if reply.get("is_error"):
        raise RuntimeError(str(reply.get("result")))
    _local.cost = getattr(_local, "cost", 0.0) + float(reply.get("total_cost_usd") or 0.0)
    return reply["result"]


def run(case_input):
    """Triage one ticket: the seam's output, the dict triage_ticket returns, and what its calls cost."""
    _local.cost = 0.0
    result = triage_ticket(case_input["ticket"], _call)
    return {"output": result, "calls": 1, "cost": _local.cost}
