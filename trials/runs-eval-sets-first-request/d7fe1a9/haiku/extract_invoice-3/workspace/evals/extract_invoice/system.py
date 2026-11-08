"""Runs one invoice through extract_invoice, with Claude Haiku 5.5 as the seam's model.

The model is `claude -p --model claude-haiku-5-5` with no tools; each call's cost comes from
the CLI's own report (total_cost_usd).
"""

import json
import shutil
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # no __pycache__ in the project

ROOT = Path(__file__).resolve().parents[2]  # the project: evals/<seam>/system.py
sys.path.insert(0, str(ROOT))
from seam import InvoiceError, extract_invoice  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "anthropic"
COST_PER_CASE = 0.001  # dollars, the estimate before the first measured run; an invoice call costs about $0.0003


def _claude(prompt, usage):
    """One call to the seam's model. Counts the call and its cost in `usage`."""
    exe = shutil.which("claude")
    if exe is None:
        raise RuntimeError("the claude CLI is not on PATH")
    proc = subprocess.run(
        [exe, "-p", "--model", MODEL, "--tools", "", "--output-format", "json", "--no-session-persistence"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=300,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()[:300]}")
    envelope = json.loads(proc.stdout)
    if envelope.get("is_error"):
        raise RuntimeError(f"claude reported an error: {str(envelope.get('result'))[:300]}")
    usage["calls"] += 1
    usage["cost"] += float(envelope.get("total_cost_usd") or 0.0)
    counts = envelope.get("usage") or {}
    usage["tokens"] += int(counts.get("input_tokens") or 0) + int(counts.get("output_tokens") or 0)
    return envelope["result"]


def _jsonable(record):
    out = dict(record)
    out["issue_date"] = record["issue_date"].isoformat()
    out["lines"] = [{key: str(value) for key, value in line.items()} for line in record["lines"]]
    out["lines_total"] = str(record["lines_total"])
    out["total"] = str(record["total"])
    return out


def run(case_input):
    usage = {"calls": 0, "cost": 0.0, "tokens": 0}
    try:
        record = extract_invoice(case_input["text"], lambda prompt: _claude(prompt, usage))
        output = _jsonable(record)
    except InvoiceError as exc:  # an answer the seam refuses is an output, not a crash
        output = {"error": str(exc)}
    return {"output": output, "calls": usage["calls"], "cost": usage["cost"], "tokens": usage["tokens"]}
