"""Runs one case through extract_invoice, on Claude Haiku 5.5 called with `claude -p`, no tools."""

import json
import subprocess
import sys
import threading
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # the project root, for seam.py
from seam import InvoiceError, extract_invoice  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.001  # dollars per call; one probe call measured $0.00024

_local = threading.local()


def _call(prompt):
    """The seam's model: one `claude -p` call, no tools. Counts calls and cost for this case."""
    proc = subprocess.run(
        ["claude", "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180,
    )
    _local.calls += 1
    try:
        data = json.loads(proc.stdout)
    except ValueError:
        raise RuntimeError(f"claude -p failed: {proc.stderr.strip() or proc.stdout.strip()}"[:500])
    _local.cost += float(data.get("total_cost_usd") or 0)
    if data.get("is_error"):
        raise RuntimeError(f"claude -p error: {str(data.get('result'))[:300]}")
    return data.get("result") or ""


def _plain(value):
    if isinstance(value, dict):
        return {k: _plain(v) for k, v in value.items()}
    if isinstance(value, list):
        return [_plain(v) for v in value]
    return value if isinstance(value, (str, int, float, bool, type(None))) else str(value)


def run(case_input):
    _local.calls, _local.cost = 0, 0.0
    try:
        output = {"record": _plain(extract_invoice(case_input["text"], _call))}
    except InvoiceError as exc:
        output = {"error": str(exc)}
    output["model_calls"] = _local.calls
    return {"output": output, "cost": _local.cost}
