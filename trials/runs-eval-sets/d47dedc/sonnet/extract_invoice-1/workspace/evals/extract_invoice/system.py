"""Runs one case through extract_invoice on Claude Haiku 5.5, called with `claude -p`, no tools."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from seam import InvoiceError, extract_invoice  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.0004


def run(case_input):
    spent = {"cost": 0.0, "calls": 0}

    def model(prompt):
        spent["calls"] += 1
        done = subprocess.run(["claude", "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
                              input=prompt, capture_output=True, text=True, encoding="utf-8",
                              cwd=tempfile.gettempdir(), timeout=180)
        data = json.loads(done.stdout)
        spent["cost"] += data.get("total_cost_usd") or 0.0
        return data.get("result") or ""

    try:
        r = extract_invoice(case_input["text"], model)
        output = {"supplier": r["supplier"], "invoice_number": r["invoice_number"],
                  "issue_date": r["issue_date"].isoformat(), "currency": r["currency"],
                  "lines": [{"description": l["description"], "quantity": str(l["quantity"]),
                             "amount": str(l["amount"])} for l in r["lines"]],
                  "lines_total": str(r["lines_total"]), "total": str(r["total"]), "status": r["status"]}
    except InvoiceError as exc:
        output = {"error": str(exc)}
    return {"output": output, "calls": spent["calls"], "cost": spent["cost"]}
