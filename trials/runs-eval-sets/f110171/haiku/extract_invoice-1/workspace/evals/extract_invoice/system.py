"""The adapter: runs one case through extract_invoice in seam.py, with the model Claude Haiku 5.5
called through the Claude Code CLI with no tools."""

import json
import subprocess
import sys
import time
from pathlib import Path
from datetime import date
from decimal import Decimal

PROJECT = Path(__file__).resolve().parents[2]  # evals/extract_invoice/system.py -> the project root
if str(PROJECT) not in sys.path:
    sys.path.insert(0, str(PROJECT))

from seam import InvoiceError, extract_invoice  # noqa: E402

MODEL = "claude-haiku-5-5"  # called, and logged on every row; --model replaces it
PROVIDER = "claude-cli"     # logged on every row
COST_PER_CASE = 0.002       # dollars per call, the estimate before a run (measured: about 0.0002 per short call)


ATTEMPTS = 3  # the CLI sometimes crashes at start-up (a Windows exit code, no output): retried, not scored


def _claude(prompt):
    """One call to the model, with no tools. Returns the answer text and its cost; raises when the CLI
    fails on every attempt."""
    for attempt in range(1, ATTEMPTS + 1):
        proc = subprocess.run(
            ["claude", "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
            input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=300,
        )
        if proc.returncode == 0 and proc.stdout.strip():
            break
    else:
        raise RuntimeError(f"claude exited {proc.returncode} in {ATTEMPTS} attempts: {proc.stderr.strip()[:300]}")
    data = json.loads(proc.stdout)
    if data.get("is_error"):
        raise RuntimeError(f"claude reported an error: {str(data.get('result'))[:300]}")
    return data["result"], float(data.get("total_cost_usd") or 0.0)


def _plain(value):
    """The seam's record as JSON-ready values: dates as ISO strings, decimals as strings."""
    if isinstance(value, dict):
        return {k: _plain(v) for k, v in value.items()}
    if isinstance(value, list):
        return [_plain(v) for v in value]
    if isinstance(value, date):
        return value.isoformat()
    if isinstance(value, Decimal):
        return str(value)
    return value


def run(case_input):
    costs = []

    def model(prompt):
        answer, cost = _claude(prompt)
        costs.append(cost)
        return answer

    start = time.perf_counter()
    try:
        output = _plain(extract_invoice(case_input["text"], model))
    except InvoiceError as exc:
        output = {"error": str(exc)}
    return {"output": output, "calls": len(costs), "cost": sum(costs), "seconds": time.perf_counter() - start}
