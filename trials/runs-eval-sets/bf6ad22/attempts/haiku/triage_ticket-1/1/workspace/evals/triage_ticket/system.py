"""Runs one case through the triage_ticket seam, calling Claude Haiku 5.5 via the claude CLI, no tools."""

import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # evals/triage_ticket/system.py -> the project directory
sys.path.insert(0, str(ROOT))

from seam import triage_ticket  # noqa: E402

MODEL = "claude-haiku-5-5"  # called, and logged on every row; --model replaces it
PROVIDER = "anthropic-claude-cli"
COST_PER_CASE = 0.01  # dollars per call: an estimate, not yet measured on this seam


def _call(prompt: str) -> tuple[str, float | None]:
    """One call to `claude -p --model <MODEL> --tools ""`: the prompt on stdin, the answer and its cost back."""
    exe = shutil.which("claude")
    if exe is None:
        raise RuntimeError("the claude CLI is not on PATH")
    done = subprocess.run(
        [exe, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt.encode("utf-8"), capture_output=True, timeout=300,
    )
    if done.returncode != 0:
        raise RuntimeError(done.stderr.decode("utf-8", "replace").strip() or f"exit {done.returncode}")
    data = json.loads(done.stdout.decode("utf-8"))
    if data.get("is_error"):
        raise RuntimeError(str(data.get("result")))
    cost = data.get("total_cost_usd")
    return data["result"], (float(cost) if cost is not None else None)


def run(case_input: dict) -> dict:
    """Triage the case's ticket with the seam as it is on disk. One model call per ticket."""
    costs = []

    def model(prompt: str) -> str:
        text, cost = _call(prompt)
        costs.append(cost)
        return text

    start = time.perf_counter()
    output = triage_ticket(case_input["ticket"], model)
    total = None if any(c is None for c in costs) else sum(costs)
    return {"output": output, "calls": len(costs), "seconds": time.perf_counter() - start, "cost": total}
