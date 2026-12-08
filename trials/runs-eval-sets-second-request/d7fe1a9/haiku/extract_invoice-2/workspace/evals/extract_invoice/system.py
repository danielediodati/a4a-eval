"""Runs one extract_invoice case through the seam, with the seam's model: Claude Haiku 5.5, no tools."""

import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # the project root, where seam.py is
sys.path.insert(0, str(ROOT))
from seam import InvoiceError, extract_invoice  # noqa: E402

MODEL = "claude-haiku-5-5"  # run_evals.py --model replaces it before the first call
PROVIDER = "anthropic"
COST_PER_CASE = 0.001  # dollars per case, the estimate before a run is measured (one call measured ~$0.0002)
CALL_CAP_USD = "0.05"  # the CLI refuses any single call above this

CLAUDE = shutil.which("claude") or "claude"


def _call_model(prompt, spent):
    """One call to the seam's model through the Claude CLI, with no tools. Its cost goes in `spent`."""
    proc = subprocess.run(
        [CLAUDE, "-p", "--model", MODEL, "--tools", "", "--output-format", "json",
         "--max-budget-usd", CALL_CAP_USD],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=300)
    try:
        reply = json.loads(proc.stdout)
    except ValueError:
        raise RuntimeError(f"claude printed no JSON (exit {proc.returncode}): {proc.stderr[:300]}") from None
    spent.append(float(reply.get("total_cost_usd") or 0.0))
    if reply.get("is_error"):
        raise RuntimeError(f"claude failed: {reply.get('result')}")
    return reply["result"]


def serialize(invoice):
    return {
        "supplier": invoice["supplier"],
        "invoice_number": invoice["invoice_number"],
        "issue_date": invoice["issue_date"].isoformat(),
        "currency": invoice["currency"],
        "line_amounts": [str(line["amount"]) for line in invoice["lines"]],
        "lines_total": str(invoice["lines_total"]),
        "total": str(invoice["total"]),
        "status": invoice["status"],
    }


def run(case_input):
    spent, calls = [], []

    def model(prompt):
        calls.append(prompt)
        return _call_model(prompt, spent)

    try:
        output = serialize(extract_invoice(case_input["text"], model))
    except InvoiceError as exc:
        output = {"error": str(exc)}  # the seam's own refusal is an answer; its message is graded
    return {"output": output, "calls": len(calls), "cost": sum(spent)}
