"""Runs one ticket through triage_ticket, on the model the set names: claude -p with no tools."""

import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # the project: evals/triage_ticket/system.py
sys.path.insert(0, str(ROOT))
from seam import triage_ticket  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "anthropic-claude-cli"
COST_PER_CASE = 0.002  # dollars per call, the estimate before a run; measured costs replace it


def _ask(prompt):
    """One call to the model: the text of its answer and what the call cost, or None when unknown."""
    exe = shutil.which("claude")
    if exe is None:
        raise RuntimeError("claude is not on PATH")
    done = subprocess.run(
        [exe, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=300,
    )
    if done.returncode != 0:
        raise RuntimeError(done.stderr.strip() or f"exit {done.returncode}")
    reply = json.loads(done.stdout)
    if reply.get("is_error"):
        raise RuntimeError(str(reply.get("result")))
    return reply["result"], reply.get("total_cost_usd")


def run(case_input):
    costs = []

    def model(prompt):
        text, cost = _ask(prompt)
        costs.append(cost)
        return text

    start = time.perf_counter()
    output = triage_ticket(dict(case_input), model)
    cost = None if (not costs or any(c is None for c in costs)) else sum(costs)
    return {"output": output, "calls": len(costs), "cost": cost,
            "seconds": time.perf_counter() - start}
