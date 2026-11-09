"""Runs one case through extract_invoice on Claude Haiku 5.5 (claude -p, no tools)."""

import json
import shutil
import subprocess
import sys
from datetime import date
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from seam import InvoiceError, extract_invoice  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.0003


def _plain(value):
    if isinstance(value, Decimal):
        return str(value)
    if isinstance(value, date):
        return value.isoformat()
    if isinstance(value, dict):
        return {k: _plain(v) for k, v in value.items()}
    if isinstance(value, list):
        return [_plain(v) for v in value]
    return value


def run(case_input):
    calls, cost = [], [0.0]
    exe = shutil.which("claude") or "claude"

    def model(prompt):
        calls.append(prompt)
        proc = subprocess.run([exe, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
                              input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180)
        if proc.returncode != 0:
            raise RuntimeError(f"claude failed: {proc.stderr.strip() or proc.stdout.strip()}")
        envelope = json.loads(proc.stdout)
        cost[0] += envelope.get("total_cost_usd") or 0.0
        return envelope.get("result") or ""

    try:
        result, error = _plain(extract_invoice(case_input["text"], model)), None
    except InvoiceError as exc:
        result, error = None, str(exc)
    return {"output": {"result": result, "error": error, "calls": len(calls)}, "cost": cost[0]}
