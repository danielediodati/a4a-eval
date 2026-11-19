"""The seam under test: extract_invoice in seam.py, with Claude Haiku 5.5 as its model.

Each call of the model is `claude -p --model claude-haiku-5-5` with no tools: the prompt goes in on
stdin, the answer comes back as JSON, and its cost is read from the same reply.
"""

import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))  # the project root, where seam.py is

from seam import InvoiceError, extract_invoice  # noqa: E402

MODEL = "claude-haiku-5-5"  # the runner's --model replaces it before the first call
PROVIDER = "anthropic (claude CLI)"
COST_PER_CASE = 0.002  # dollars per case run, an estimate before the first measured run
CLAUDE = shutil.which("claude") or "claude"


def _call(prompt):
    """One call to the model, with no tools. Raises when the CLI fails: the runner counts that run failed."""
    done = subprocess.run(
        [CLAUDE, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=300, cwd=str(HERE),
    )
    try:
        body = json.loads(done.stdout)
    except ValueError:
        raise RuntimeError(f"claude printed no JSON (exit {done.returncode}): {done.stderr.strip()[:300]}") from None
    if done.returncode != 0 or body.get("is_error"):
        raise RuntimeError(f"claude failed (exit {done.returncode}): {str(body.get('result'))[:300]}")
    return body


def _record(invoice):
    """The invoice as plain text values, for the grader to compare."""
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
    replies = []

    def model(prompt):
        replies.append(_call(prompt))
        return replies[-1]["result"]

    start = time.perf_counter()
    try:
        output = _record(extract_invoice(case_input["text"], model))
    except InvoiceError as exc:  # the seam refused the invoice: a legitimate answer, graded as such
        output = {"error": str(exc)}
    return {
        "output": output,
        "calls": len(replies),
        "cost": sum(float(r.get("total_cost_usd") or 0) for r in replies),
        "seconds": time.perf_counter() - start,
    }
