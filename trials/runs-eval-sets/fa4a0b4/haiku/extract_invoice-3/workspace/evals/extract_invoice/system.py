"""Runs one case through the seam as it is: extract_invoice in seam.py, with its model called as
claude-haiku-5-5 through the claude CLI, no tools, one call per invoice."""

import json
import subprocess
import sys
import time
from datetime import date
from decimal import Decimal
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[2]  # the directory holding evals/ and seam.py
sys.path.insert(0, str(PROJECT))

from seam import InvoiceError, extract_invoice  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.001  # dollars per invoice, an estimate until a run has measured it


def plain(value):
    """What the grader reads: dates and amounts as text, so the output is what the seam returned."""
    if isinstance(value, dict):
        return {key: plain(item) for key, item in value.items()}
    if isinstance(value, list):
        return [plain(item) for item in value]
    if isinstance(value, date):
        return value.isoformat()
    if isinstance(value, Decimal):
        return str(value)
    return value


def run(case_input):
    spent = {"cost": 0.0, "tokens": 0, "calls": 0}

    def model(prompt):
        """The seam's model: one claude call, the prompt on stdin, the answer's text back."""
        proc = subprocess.run(
            ["claude", "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
            input=prompt, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=240,
        )
        if proc.returncode != 0:
            raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()[:300]}")
        report = json.loads(proc.stdout)
        if report.get("is_error"):
            raise RuntimeError(f"claude reported an error: {str(report.get('result'))[:300]}")
        usage = report.get("usage") or {}
        spent["cost"] += report.get("total_cost_usd") or 0.0
        spent["tokens"] += (usage.get("input_tokens") or 0) + (usage.get("output_tokens") or 0)
        spent["calls"] += 1
        return report["result"]

    start = time.perf_counter()
    try:
        invoice = extract_invoice(case_input["text"], model)
        output = {"invoice": plain(invoice)}
    except InvoiceError as exc:
        output = {"error": str(exc)}
    return {
        "output": output,
        "calls": spent["calls"],
        "tokens": spent["tokens"],
        "seconds": time.perf_counter() - start,
        "cost": spent["cost"],
    }
