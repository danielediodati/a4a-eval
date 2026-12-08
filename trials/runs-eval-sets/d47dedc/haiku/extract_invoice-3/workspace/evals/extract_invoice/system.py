"""The seam under test: extract_invoice (seam.py), whose model is Claude Haiku 5.5, called through the
claude CLI with no tools. run() takes one case's input and returns what the seam made of it."""

import json
import shutil
import subprocess
import sys
from datetime import date
from decimal import Decimal
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT))

import seam  # noqa: E402  read from disk as it is, so a break written into it reaches the run

MODEL = "claude-haiku-5-5"
COST_PER_CASE = 0.001  # dollars per case run, a planning estimate; measured calls cost about $0.0002


def ask(prompt):
    """One call to the model: the prompt on stdin, no tools. Returns the answer and what it cost."""
    exe = shutil.which("claude")
    if exe is None:
        raise RuntimeError("the claude CLI is not on PATH")
    done = subprocess.run(
        [exe, "-p", "--model", MODEL, "--tools", "", "--output-format", "json", "--max-budget-usd", "0.05"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
    if done.returncode != 0:
        raise RuntimeError(f"claude exited {done.returncode}: {done.stderr.strip()[:300]}")
    reply = json.loads(done.stdout)
    if reply.get("is_error"):
        raise RuntimeError(f"claude reported an error: {str(reply.get('result'))[:300]}")
    return reply["result"], float(reply.get("total_cost_usd") or 0.0)


def plain(value):
    """The record as JSON-ready data: Decimals as strings, dates as ISO dates."""
    if isinstance(value, dict):
        return {key: plain(item) for key, item in value.items()}
    if isinstance(value, list):
        return [plain(item) for item in value]
    if isinstance(value, Decimal):
        return str(value)
    if isinstance(value, date):
        return value.isoformat()
    return value


def run(case_input):
    spent = 0.0

    def model(prompt):
        nonlocal spent
        answer, dollars = ask(prompt)
        spent += dollars
        return answer

    try:
        record = seam.extract_invoice(case_input["invoice"], model)
    except seam.InvoiceError as exc:
        return {"output": {"error": str(exc)}, "cost": spent}
    return {"output": plain(record), "cost": spent}
