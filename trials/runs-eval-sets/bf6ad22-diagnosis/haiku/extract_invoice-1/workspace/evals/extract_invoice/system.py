"""Adapter: runs one invoice case through extract_invoice, with the model called through the Claude CLI."""

import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # the project root, holding seam.py
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from seam import InvoiceError, extract_invoice  # noqa: E402  (read from disk on each start of the runner)

MODEL = "claude-haiku-5-5"  # called, and logged on every row; --model replaces it
PROVIDER = "claude-cli"  # logged on every row
COST_PER_CASE = 0.002  # dollars per call, the estimate before a run (measured calls cost about 0.001)


def _claude(prompt, model):
    """One call to the model, through `claude -p` with no tools. Returns (answer, dollars)."""
    exe = shutil.which("claude") or "claude"
    done = subprocess.run(
        [exe, "-p", "--model", model, "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300,
    )
    if done.returncode != 0:
        raise RuntimeError(f"claude exited {done.returncode}: {done.stderr.strip()[:300]}")
    data = json.loads(done.stdout)
    return data.get("result") or "", float(data.get("total_cost_usd") or 0.0)


def _plain(invoice):
    """The invoice as strings, so it is JSON-ready and the grader compares text and numbers alike."""
    return {
        "supplier": invoice["supplier"],
        "invoice_number": invoice["invoice_number"],
        "issue_date": invoice["issue_date"].isoformat(),
        "currency": invoice["currency"],
        "lines": [
            {"description": line["description"], "quantity": str(line["quantity"]),
             "unit_price": str(line["unit_price"]), "amount": str(line["amount"])}
            for line in invoice["lines"]
        ],
        "lines_total": str(invoice["lines_total"]),
        "total": str(invoice["total"]),
        "status": invoice["status"],
    }


def run(case_input):
    spent = []

    def model(prompt):
        answer, dollars = _claude(prompt, MODEL)
        spent.append(dollars)
        return answer

    try:
        invoice = extract_invoice(case_input["text"], model)
        output = {"record": _plain(invoice)}
    except InvoiceError as exc:  # the seam refused the answer: a plain failure of the case
        output = {"error": str(exc)}
    return {"output": output, "calls": len(spent), "cost": sum(spent)}
