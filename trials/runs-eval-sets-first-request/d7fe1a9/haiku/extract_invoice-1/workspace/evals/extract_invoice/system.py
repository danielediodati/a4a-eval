"""Runs one invoice through extract_invoice, with Claude Haiku 5.5 as the seam's model."""

import json
import shutil
import subprocess
import sys
from decimal import Decimal
from pathlib import Path

# seam.py sits at the project root, two directories above this file (evals/<seam>/system.py).
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from seam import InvoiceError, extract_invoice  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "anthropic"
COST_PER_CASE = 0.0005  # a short prompt measured at about $0.0002 a call; invoices are longer

CLAUDE = shutil.which("claude") or "claude"


def _ask(prompt):
    """One call to Claude Haiku 5.5 through the CLI, with no tools. Returns the answer and its cost."""
    proc = subprocess.run(
        [CLAUDE, "-p", "--model", MODEL, "--tools", "", "--output-format", "json",
         "--no-session-persistence"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=300,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"claude exited with {proc.returncode}: {proc.stderr[:300]}")
    data = json.loads(proc.stdout)
    if data.get("is_error"):
        raise RuntimeError(f"claude reported an error: {data.get('result')}")
    return data["result"], float(data.get("total_cost_usd") or 0.0)


def _serialise(record):
    """The seam's record as strings, so the grader compares what the ledger would receive."""
    return {
        "supplier": record["supplier"],
        "invoice_number": record["invoice_number"],
        "issue_date": record["issue_date"].isoformat(),
        "currency": record["currency"],
        "lines": [{key: str(value) if isinstance(value, Decimal) else value
                   for key, value in line.items()} for line in record["lines"]],
        "lines_total": str(record["lines_total"]),
        "total": str(record["total"]),
        "status": record["status"],
    }


def run(case_input):
    answers, cost = [], 0.0

    def model(prompt):
        nonlocal cost
        answer, spent = _ask(prompt)
        answers.append(answer)
        cost += spent
        return answer

    try:
        output = _serialise(extract_invoice(case_input["text"], model))
    except InvoiceError as exc:
        output = {"error": str(exc)}
    return {"output": output, "calls": len(answers), "cost": cost, "raw": answers}
