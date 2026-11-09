"""Runs one case through extract_invoice on Claude Haiku 5.5, called with `claude -p`, no tools."""

import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # the project root, for seam.py
from seam import InvoiceError, extract_invoice  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "anthropic (claude -p)"
COST_PER_CASE = 0.0005  # dollars per call; one call measured $0.00024


def _claude(prompt, usage):
    proc = subprocess.run(
        ["claude", "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"claude -p failed: {proc.stderr.strip() or proc.stdout.strip()}")
    reply = json.loads(proc.stdout)
    usage["cost"] += reply.get("total_cost_usd") or 0.0
    return reply.get("result") or ""


def _jsonable(result):
    out = {k: v for k, v in result.items() if k != "lines"}
    out["lines"] = [{k: str(v) for k, v in line.items()} for line in result["lines"]]
    return {k: (v if isinstance(v, (str, list)) else str(v)) for k, v in out.items()}


def run(case_input):
    """case_input: {"text": invoice text} for the real model, plus {"stub": answer} to give the seam a
    canned model answer instead (cases of the seam's own code, which cost nothing)."""
    usage = {"cost": 0.0, "calls": 0}

    def model(prompt):
        usage["calls"] += 1
        if "stub" in case_input:
            return case_input["stub"]
        return _claude(prompt, usage)

    try:
        result = extract_invoice(case_input["text"], model)
        output = {"ok": True, "result": _jsonable(result), "calls": usage["calls"]}
    except InvoiceError as exc:
        output = {"ok": False, "error": str(exc), "calls": usage["calls"]}
    return {"output": output, "cost": usage["cost"]}
