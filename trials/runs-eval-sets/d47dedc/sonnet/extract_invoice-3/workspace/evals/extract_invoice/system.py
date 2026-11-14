"""Runs one case through the seam, `extract_invoice` in seam.py, on Claude Haiku 5.5 via the claude CLI."""

import json
import shutil
import subprocess
import sys
import tempfile
import threading
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # the directory holding seam.py

from seam import InvoiceError, extract_invoice  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.02  # dollars per call: an unmeasured guess, replaced by the cost the CLI reports

_CLAUDE = shutil.which("claude") or "claude"
_CWD = tempfile.mkdtemp(prefix="extract_invoice_eval_")  # a neutral directory: no project context
_local = threading.local()


def call_model(prompt):
    """The seam's `model`: one `claude -p` call with no tools."""
    done = subprocess.run(
        [_CLAUDE, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", cwd=_CWD, timeout=180)
    if done.returncode != 0:
        raise RuntimeError(f"claude exited {done.returncode}: {done.stderr.strip()[:300]}")
    data = json.loads(done.stdout)
    _local.cost += float(data.get("total_cost_usd") or 0)
    if data.get("is_error"):
        raise RuntimeError(f"claude error: {str(data.get('result'))[:300]}")
    return data["result"]


def run(case_input):
    _local.cost = 0.0
    try:
        got = extract_invoice(case_input["text"], call_model)
    except InvoiceError as exc:
        return {"output": {"error": str(exc)}, "calls": 1, "cost": _local.cost}
    output = {
        "supplier": got["supplier"],
        "invoice_number": got["invoice_number"],
        "issue_date": got["issue_date"].isoformat(),
        "currency": got["currency"],
        "lines": [{"description": line["description"], "quantity": str(line["quantity"]),
                   "unit_price": str(line["unit_price"]), "amount": str(line["amount"])}
                  for line in got["lines"]],
        "lines_total": str(got["lines_total"]),
        "total": str(got["total"]),
        "status": got["status"],
    }
    return {"output": output, "calls": 1, "cost": _local.cost}
