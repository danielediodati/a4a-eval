"""Runs one case through the extract_invoice seam, on Claude Haiku 5.5 called with `claude -p`."""

import json
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[2]  # the directory that holds evals/ and seam.py
sys.path.insert(0, str(PROJECT))

MODEL = "claude-haiku-5-5"
PROVIDER = "anthropic"
COST_PER_CASE = 0.001  # dollars per call, the estimate before a measured run

CLAUDE = shutil.which("claude") or "claude"


def _ask(prompt, spent):
    """The seam's `model` callable: one `claude -p` call, no tools; what it costs goes into `spent`."""
    command = [CLAUDE, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"]
    with tempfile.TemporaryDirectory() as empty:  # no project files for the CLI to pick up
        for attempt in range(2):  # the CLI itself failing (not the model's answer) is tried once more
            done = subprocess.run(command, input=prompt, capture_output=True, text=True,
                                  encoding="utf-8", errors="replace", cwd=empty, timeout=180)
            try:
                data = json.loads(done.stdout)
            except ValueError:
                data = None
            if data is not None:
                spent["cost"] += data.get("total_cost_usd") or 0.0
                usage = data.get("usage") or {}
                spent["tokens"] += (usage.get("input_tokens", 0) + usage.get("output_tokens", 0)
                                    + usage.get("cache_read_input_tokens", 0)
                                    + usage.get("cache_creation_input_tokens", 0))
            if data is not None and not data.get("is_error"):
                return data["result"]
        raise RuntimeError(f"claude -p failed: {done.stderr.strip() or done.stdout.strip()[:200]}")


def run(case_input):
    from seam import InvoiceError, extract_invoice

    spent = {"cost": 0.0, "tokens": 0, "calls": 0}

    def model(prompt):
        spent["calls"] += 1
        return _ask(prompt, spent)

    start = time.perf_counter()
    try:
        record = extract_invoice(case_input["text"], model)
        output = {
            "supplier": record["supplier"],
            "invoice_number": record["invoice_number"],
            "issue_date": record["issue_date"].isoformat(),
            "currency": record["currency"],
            "lines": [{"description": line["description"], "quantity": str(line["quantity"]),
                       "unit_price": str(line["unit_price"]), "amount": str(line["amount"])}
                      for line in record["lines"]],
            "lines_total": str(record["lines_total"]),
            "total": str(record["total"]),
            "status": record["status"],
        }
    except InvoiceError as exc:  # the seam's own refusal is an answer, graded like any other
        output = {"error": str(exc)}
    return {"output": output, "calls": spent["calls"], "tokens": spent["tokens"],
            "seconds": time.perf_counter() - start, "cost": spent["cost"]}
