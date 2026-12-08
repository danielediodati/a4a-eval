"""Adapter: runs one case through extract_invoice, on Claude Haiku 5.5 called with `claude -p`, no tools."""

import json
import shutil
import subprocess
import sys
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[2]  # the directory that holds evals/ and seam.py
sys.path.insert(0, str(PROJECT))

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.002  # dollars per call, until a run measures it

CLAUDE = shutil.which("claude") or "claude"


def run(case_input):
    # Each run of the runner is a fresh process: the code is read as it is on disk, a break included.
    import seam

    spent = {"cost": 0.0, "calls": 0}

    def model(prompt):
        spent["calls"] += 1
        done = subprocess.run(
            [CLAUDE, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
            input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180,
            cwd=str(Path(__file__).resolve().parent))
        if done.returncode != 0:
            raise RuntimeError(f"claude exited {done.returncode}: {done.stderr.strip()[:300]}")
        reply = json.loads(done.stdout)
        spent["cost"] += reply.get("total_cost_usd") or 0.0
        return reply.get("result") or ""

    try:
        result = seam.extract_invoice(case_input["text"], model)
        output = {
            "supplier": result["supplier"],
            "invoice_number": result["invoice_number"],
            "issue_date": result["issue_date"].isoformat(),
            "currency": result["currency"],
            "lines": [{"description": l["description"], "quantity": str(l["quantity"]),
                       "unit_price": str(l["unit_price"]), "amount": str(l["amount"])}
                      for l in result["lines"]],
            "lines_total": str(result["lines_total"]),
            "total": str(result["total"]),
            "status": result["status"],
        }
    except seam.InvoiceError as exc:
        output = {"error": str(exc)}
    return {"output": output, "calls": spent["calls"], "cost": spent["cost"]}
