"""Runs one case through the real seam, `extract_invoice` in seam.py, on Claude Haiku 5.5."""

import json
import shutil
import subprocess
import sys
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from seam import InvoiceError, extract_invoice  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.003  # dollars per call, an estimate until a run measures it
TIMEOUT = 180


def _plain(value):
    """Make the seam's record JSON-safe: Decimals and dates as strings."""
    if isinstance(value, dict):
        return {k: _plain(v) for k, v in value.items()}
    if isinstance(value, list):
        return [_plain(v) for v in value]
    if isinstance(value, Decimal):
        return str(value)
    if hasattr(value, "isoformat"):
        return value.isoformat()
    return value


def run(case_input):
    stats = {"calls": 0, "cost": 0.0}

    def model(prompt):
        stats["calls"] += 1
        proc = subprocess.run(
            [shutil.which("claude") or "claude", "-p", "--model", MODEL, "--tools", "",
             "--output-format", "json"],
            input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=TIMEOUT)
        if proc.returncode != 0:
            raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()[:300]}")
        reply = json.loads(proc.stdout)
        stats["cost"] += reply.get("total_cost_usd") or 0.0
        return reply.get("result") or ""

    try:
        record = _plain(extract_invoice(case_input["text"], model))
        output = {"error": None, "record": record, "calls": stats["calls"]}
    except InvoiceError as exc:
        output = {"error": str(exc), "record": None, "calls": stats["calls"]}
    return {"output": output, "cost": stats["cost"]}
