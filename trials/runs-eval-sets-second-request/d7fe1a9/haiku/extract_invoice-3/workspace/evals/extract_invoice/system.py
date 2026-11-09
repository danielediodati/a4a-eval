"""Adapter: runs one invoice through extract_invoice, on the seam's model, Claude Haiku 5.5 via `claude -p` with no tools."""

import json
import shutil
import subprocess
import sys
from datetime import date
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # the project root, where seam.py is
from seam import InvoiceError, extract_invoice  # noqa: E402

MODEL = "claude-haiku-5-5"  # the seam's model; --model replaces it
PROVIDER = "anthropic"
COST_PER_CASE = 0.002  # dollars per call, an estimate; measured runs replace it


def _ask_claude(prompt: str, model: str) -> tuple[str, float]:
    exe = shutil.which("claude")
    if exe is None:
        raise RuntimeError("the claude CLI is not on the PATH")
    proc = subprocess.run(
        [exe, "-p", "--model", model, "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=300,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()[:300]}")
    reply = json.loads(proc.stdout)
    if reply.get("is_error"):
        raise RuntimeError(f"claude reported an error: {reply.get('result')}")
    return reply["result"], float(reply.get("total_cost_usd") or 0.0)


def _plain(value):
    """The record as JSON-ready data, so the run file can hold it."""
    if isinstance(value, dict):
        return {k: _plain(v) for k, v in value.items()}
    if isinstance(value, list):
        return [_plain(v) for v in value]
    if isinstance(value, Decimal):
        return str(value)
    if isinstance(value, date):
        return value.isoformat()
    return value


def run(case_input: dict) -> dict:
    calls = {"count": 0, "cost": 0.0}

    def model(prompt: str) -> str:
        calls["count"] += 1
        answer, cost = _ask_claude(prompt, MODEL)
        calls["cost"] += cost
        return answer

    try:
        output = {"record": _plain(extract_invoice(case_input["text"], model))}
    except InvoiceError as exc:
        output = {"error": str(exc)}
    return {"output": output, "calls": calls["count"], "cost": calls["cost"]}
