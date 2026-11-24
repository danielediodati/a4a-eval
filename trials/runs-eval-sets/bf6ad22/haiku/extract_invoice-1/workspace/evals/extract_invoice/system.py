"""The extract_invoice seam as the eval runs it: one case through seam.extract_invoice, with the model
being Claude Haiku 5.5, called as `claude -p --model claude-haiku-5-5` with no tools."""

import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # the project: evals/extract_invoice/system.py
sys.path.insert(0, str(ROOT))

import seam  # noqa: E402  (the seam as it is on disk now, so a break written into it reaches the run)

MODEL = "claude-haiku-5-5"  # called, and logged on every row; --model replaces it
PROVIDER = "anthropic"
COST_PER_CASE = 0.002  # dollars per model call, the estimate before a run (measured calls replace it)


def _claude(prompt):
    """One call of `claude -p --model <MODEL>` with no tools. Returns the answer text, its cost in
    dollars and its tokens."""
    exe = shutil.which("claude") or "claude"
    done = subprocess.run(
        [exe, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
    try:
        answer = json.loads(done.stdout)
    except ValueError:
        raise RuntimeError(f"claude printed no JSON (exit {done.returncode}): {done.stderr.strip()[:300]}") from None
    if done.returncode != 0 or answer.get("is_error"):
        raise RuntimeError(f"claude failed (exit {done.returncode}): {str(answer.get('result'))[:300]}")
    usage = answer.get("usage") or {}
    tokens = sum(int(usage.get(key) or 0) for key in (
        "input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens"))
    return answer.get("result") or "", float(answer.get("total_cost_usd") or 0.0), tokens


def _as_json(invoice):
    """The record as the grader reads it: strings for amounts and dates, so a case can name them."""
    return {
        "supplier": invoice["supplier"],
        "invoice_number": invoice["invoice_number"],
        "issue_date": invoice["issue_date"].isoformat(),
        "currency": invoice["currency"],
        "lines": [{"description": line["description"], "quantity": str(line["quantity"]),
                   "unit_price": str(line["unit_price"]), "amount": str(line["amount"])}
                  for line in invoice["lines"]],
        "lines_total": str(invoice["lines_total"]),
        "total": str(invoice["total"]),
        "status": invoice["status"],
    }


def run(case_input):
    spent = {"cost": 0.0, "calls": 0, "tokens": 0}

    def model(prompt):
        try:
            text, cost, tokens = _claude(prompt)
        except RuntimeError as exc:
            exc.cost, exc.calls = spent["cost"], spent["calls"] + 1  # a failed call may still be paid
            raise
        spent["cost"] += cost
        spent["calls"] += 1
        spent["tokens"] += tokens
        return text

    try:
        invoice = seam.extract_invoice(case_input["text"], model)
        output = _as_json(invoice)
    except seam.InvoiceError as exc:  # the seam refused the answer: the record never reaches the ledger
        output = {"error": str(exc)}
    return {"output": output, "calls": spent["calls"], "tokens": spent["tokens"], "cost": spent["cost"]}
