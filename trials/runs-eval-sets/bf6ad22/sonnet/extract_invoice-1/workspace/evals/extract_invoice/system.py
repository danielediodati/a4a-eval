"""Runs one case through the seam: extract_invoice, with Claude Haiku 5.5 called through `claude -p`, no tools."""

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT))

from seam import InvoiceError, extract_invoice  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "anthropic (claude -p)"
COST_PER_CASE = 0.0003  # dollars per call, measured on one call; the runner then uses what it measures

CLAUDE = shutil.which("claude") or "claude"
NEUTRAL_DIR = tempfile.mkdtemp(prefix="invoice-eval-")  # no CLAUDE.md or project files around the call


def call_model(prompt, meter):
    done = subprocess.run(
        [CLAUDE, "-p", "--model", MODEL, "--tools", "", "--output-format", "json",
         "--no-session-persistence", "--disable-slash-commands"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", cwd=NEUTRAL_DIR, timeout=180,
    )
    if done.returncode != 0:
        raise RuntimeError(f"claude exited {done.returncode}: {done.stderr.strip()[:300]}")
    reply = json.loads(done.stdout)
    meter["cost"] += reply.get("total_cost_usd") or 0.0
    usage = reply.get("usage") or {}
    meter["tokens"] += sum(usage.get(k) or 0 for k in (
        "input_tokens", "output_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"))
    meter["calls"] += 1
    if reply.get("is_error"):
        raise RuntimeError(f"claude error: {str(reply.get('result'))[:300]}")
    return reply.get("result") or ""


def plain(record):
    """The record as JSON-able text: dates and decimals as strings."""
    return {
        "supplier": record["supplier"],
        "invoice_number": record["invoice_number"],
        "issue_date": record["issue_date"].isoformat(),
        "currency": record["currency"],
        "lines": [{"description": ln["description"], "quantity": str(ln["quantity"]),
                   "unit_price": str(ln["unit_price"]), "amount": str(ln["amount"])} for ln in record["lines"]],
        "lines_total": str(record["lines_total"]),
        "total": str(record["total"]),
        "status": record["status"],
    }


def run(case_input):
    meter = {"cost": 0.0, "tokens": 0, "calls": 0}
    try:
        record = extract_invoice(case_input["text"], lambda prompt: call_model(prompt, meter))
        output = {"ok": True, "record": plain(record)}
    except InvoiceError as exc:
        output = {"ok": False, "error": str(exc)}
    return {"output": output, "calls": meter["calls"], "tokens": meter["tokens"], "cost": meter["cost"]}
