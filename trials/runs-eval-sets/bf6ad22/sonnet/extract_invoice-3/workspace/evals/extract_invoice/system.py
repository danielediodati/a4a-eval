"""Runs one case through the real extract_invoice, the model being Claude Haiku 5.5 called with
`claude -p`, no tools."""

import json
import subprocess
import sys
import tempfile
import threading
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[2]  # the directory holding evals/ and seam.py

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.0005 # dollars per call, the estimate before the first measured run

_local = threading.local()


def _model(prompt):
    done = subprocess.run(
        ["claude", "-p", "--model", MODEL, "--tools", "", "--no-session-persistence",
         "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180,
        cwd=tempfile.gettempdir(), shell=(sys.platform == "win32"))
    if done.returncode != 0:
        raise RuntimeError(f"claude exited {done.returncode}: {done.stderr.strip()[:300]}")
    reply = json.loads(done.stdout)
    _local.cost = getattr(_local, "cost", 0.0) + float(reply.get("total_cost_usd") or 0.0)
    return reply.get("result") or ""


def _plain(value):
    if isinstance(value, dict):
        return {k: _plain(v) for k, v in value.items()}
    if isinstance(value, list):
        return [_plain(v) for v in value]
    if hasattr(value, "isoformat") or type(value).__name__ == "Decimal":
        return str(value)
    return value


def run(case_input):
    sys.path.insert(0, str(PROJECT))
    import seam  # read from disk each time the runner starts: a break written into it reaches it

    _local.cost = 0.0
    try:
        record = seam.extract_invoice(case_input["text"], _model)
        output = {"record": _plain(record)}
    except seam.InvoiceError as exc:
        output = {"error": str(exc)}
    return {"output": output, "calls": 1, "cost": _local.cost or None}
