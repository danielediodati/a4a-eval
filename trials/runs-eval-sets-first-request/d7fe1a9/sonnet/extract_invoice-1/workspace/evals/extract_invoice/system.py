"""Adapter: runs one case through extract_invoice on Claude Haiku 5.5 (`claude -p`, no tools)."""

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from seam import InvoiceError, extract_invoice  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "anthropic (claude -p)"
COST_PER_CASE = 0.0004


def _claude(prompt, model, spent):
    done = subprocess.run(
        ["claude", "-p", "--model", model, "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180,
    )
    if done.returncode != 0:
        raise RuntimeError(f"claude failed: {done.stderr.strip()[:300]}")
    reply = json.loads(done.stdout)
    spent["cost"] += reply.get("total_cost_usd") or 0.0
    usage = reply.get("usage") or {}
    spent["tokens"] += (usage.get("input_tokens") or 0) + (usage.get("output_tokens") or 0) \
        + (usage.get("cache_read_input_tokens") or 0) + (usage.get("cache_creation_input_tokens") or 0)
    return reply.get("result") or ""


def _plain(value):
    if isinstance(value, dict):
        return {k: _plain(v) for k, v in value.items()}
    if isinstance(value, list):
        return [_plain(v) for v in value]
    if hasattr(value, "isoformat") or value.__class__.__name__ == "Decimal":
        return str(value)
    return value


def run(case_input):
    """case_input: {"text": ...} calls the real model; {"text": ..., "model_answer": ...} scripts the
    model's answer (for the mechanical steps of the code), still counting the call."""
    spent = {"cost": 0.0, "tokens": 0, "calls": 0}

    def model(prompt):
        spent["calls"] += 1
        if "model_answer" in case_input:
            return case_input["model_answer"]
        return _claude(prompt, MODEL, spent)

    try:
        record = extract_invoice(case_input["text"], model)
        output = {"kind": "record", "calls": spent["calls"], **_plain(record)}
    except InvoiceError as exc:
        output = {"kind": "error", "message": str(exc), "calls": spent["calls"]}
    return {"output": output, "cost": spent["cost"], "tokens": spent["tokens"]}
