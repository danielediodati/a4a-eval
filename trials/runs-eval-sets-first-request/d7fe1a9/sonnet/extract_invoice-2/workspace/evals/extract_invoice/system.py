"""Runs one case through extract_invoice on Claude Haiku 5.5, called with `claude -p`, no tools."""

import json
import shutil
import subprocess
import sys
import tempfile
import threading
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # the project root, where seam.py lives
sys.path.insert(0, str(ROOT))
from seam import InvoiceError, extract_invoice  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "anthropic (claude -p)"
COST_PER_CASE = 0.02  # dollars per call, an estimate until a run measures it

_local = threading.local()


def _call_claude(prompt):
    claude = shutil.which("claude") or "claude"
    # --tools "" gives the model no tool; the neutral cwd keeps project instructions out of the call.
    proc = subprocess.run(
        [claude, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8",
        cwd=tempfile.gettempdir(), timeout=180,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"claude -p failed: {proc.stderr.strip() or proc.stdout.strip()}")
    data = json.loads(proc.stdout)
    if data.get("is_error"):
        raise RuntimeError(f"claude -p error: {data.get('result')}")
    _local.cost += float(data.get("total_cost_usd") or 0.0)
    return data["result"]


def _plain(value):
    if isinstance(value, dict):
        return {k: _plain(v) for k, v in value.items()}
    if isinstance(value, list):
        return [_plain(v) for v in value]
    return value if isinstance(value, str) else str(value)


def run(case_input):
    _local.cost, calls = 0.0, 0
    canned = case_input.get("model_answer")

    def model(prompt):
        nonlocal calls
        calls += 1
        return canned if canned is not None else _call_claude(prompt)

    try:
        record = _plain(extract_invoice(case_input["text"], model))
        output = {"calls": calls, "error": None, "record": record}
    except InvoiceError as exc:
        output = {"calls": calls, "error": str(exc), "record": None}
    return {"output": output, "cost": _local.cost}
