"""Runs one invoice through extract_invoice, with Claude Haiku 5.5 called through the claude CLI."""

import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # the project directory, which holds seam.py
sys.path.insert(0, str(ROOT))

from seam import InvoiceError, extract_invoice  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "anthropic-claude-cli"
# Dollars per call, an estimate: no call has been measured yet, and the claude CLI reports no cost here.
COST_PER_CASE = 0.01

_CLAUDE = shutil.which("claude")


def ask(prompt):
    """One call to the model: claude -p, with no tools, the prompt on stdin."""
    if _CLAUDE is None:
        raise RuntimeError("the claude CLI is not on PATH")
    done = subprocess.run(
        [_CLAUDE, "-p", "--model", MODEL, "--tools", ""],
        input=prompt, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300,
    )
    if done.returncode != 0:
        raise RuntimeError(done.stderr.strip() or f"claude exited with {done.returncode}")
    return done.stdout


def encode(record):
    """The seam's record as plain strings, so a run file can hold it."""
    def text(value):
        return value.isoformat() if isinstance(value, date) else str(value)
    out = {key: text(value) for key, value in record.items() if key != "lines"}
    out["lines"] = [{key: text(value) for key, value in line.items()} for line in record["lines"]]
    return out


def run(case_input):
    calls = 0

    def model(prompt):
        nonlocal calls
        calls += 1
        return ask(prompt)

    try:
        record = extract_invoice(case_input["text"], model)
    except InvoiceError as exc:
        return {"output": None, "error": str(exc), "calls": calls}
    return {"output": encode(record), "calls": calls}
