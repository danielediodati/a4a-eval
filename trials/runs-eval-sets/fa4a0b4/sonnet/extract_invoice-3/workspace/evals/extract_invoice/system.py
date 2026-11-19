"""Runs one case through the seam: seam.extract_invoice, called with Claude Haiku 5.5 through
`claude -p`, no tools. The seam's code is imported from disk each time the runner starts."""

import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

MODEL = "claude-haiku-5-5"
PROVIDER = "anthropic (claude -p)"
COST_PER_CASE = 0.0005  # dollars per call, the estimate before the first measured run

PROJECT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT))
import seam  # noqa: E402

CLAUDE = shutil.which("claude") or "claude"


def _call_model(prompt, stats):
    done = subprocess.run(
        [CLAUDE, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", errors="replace",
        timeout=180, cwd=str(Path(__file__).resolve().parent),
    )
    try:
        reply = json.loads(done.stdout)
    except ValueError:
        raise RuntimeError(f"claude -p failed: {done.stderr.strip()[:300] or done.stdout[:300]}")
    stats["calls"] += 1
    stats["cost"] += reply.get("total_cost_usd") or 0.0
    usage = reply.get("usage") or {}
    stats["tokens"] += (usage.get("input_tokens") or 0) + (usage.get("output_tokens") or 0)
    if reply.get("is_error"):
        raise RuntimeError(f"claude -p error: {str(reply.get('result'))[:300]}")
    return reply.get("result") or ""


def _plain(value):
    """The seam's record as JSON-able data: dates and decimals as strings."""
    if isinstance(value, dict):
        return {k: _plain(v) for k, v in value.items()}
    if isinstance(value, list):
        return [_plain(v) for v in value]
    if isinstance(value, (str, int, float, bool)) or value is None:
        return value
    return str(value)


def run(case_input):
    stats = {"calls": 0, "cost": 0.0, "tokens": 0}
    start = time.perf_counter()
    try:
        record = seam.extract_invoice(case_input["text"], lambda p: _call_model(p, stats))
        output = {"record": _plain(record)}
    except seam.InvoiceError as exc:
        output = {"error": str(exc)}
    return {"output": output, "calls": stats["calls"], "cost": stats["cost"],
            "tokens": stats["tokens"], "seconds": time.perf_counter() - start}
