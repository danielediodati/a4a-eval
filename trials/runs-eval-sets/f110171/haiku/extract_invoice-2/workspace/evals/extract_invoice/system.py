"""Adapter: runs one invoice through seam.extract_invoice, its model being Claude Haiku 5.5 called
through the claude CLI with no tools. The seam is imported at each start of the runner, so a break
written into seam.py reaches it."""

import json
import shutil
import subprocess
import sys
import time
from datetime import date
from decimal import Decimal
from pathlib import Path

MODEL = "claude-haiku-5-5"
PROVIDER = "anthropic"
COST_PER_CASE = 0.002  # dollars per call: the estimate before a run has measured it

PROJECT = Path(__file__).resolve().parents[2]  # the directory that holds seam.py and evals/
sys.path.insert(0, str(PROJECT))
import seam  # noqa: E402


def _claude(prompt, spent):
    """One model call: the prompt on stdin, the answer as the CLI's result, no tools."""
    exe = shutil.which("claude") or "claude"
    done = subprocess.run(
        [exe, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt.encode("utf-8"), capture_output=True, timeout=300,
    )
    spent["calls"] += 1
    try:
        answer = json.loads(done.stdout.decode("utf-8"))
    except ValueError:
        raise RuntimeError(f"claude gave no JSON (exit {done.returncode}): "
                           f"{done.stderr.decode('utf-8', 'replace').strip()}") from None
    spent["cost"] += answer.get("total_cost_usd") or 0.0
    if done.returncode != 0 or answer.get("is_error"):
        raise RuntimeError(f"claude failed (exit {done.returncode}): {answer.get('result')}")
    return answer["result"]


def _plain(value):
    """The seam's result as JSON-friendly data: Decimal and date become text."""
    if isinstance(value, dict):
        return {key: _plain(item) for key, item in value.items()}
    if isinstance(value, list):
        return [_plain(item) for item in value]
    if isinstance(value, Decimal):
        return str(value)
    if isinstance(value, date):
        return value.isoformat()
    return value


def run(case_input):
    spent = {"calls": 0, "cost": 0.0}
    start = time.perf_counter()
    try:
        result = seam.extract_invoice(case_input["text"], lambda prompt: _claude(prompt, spent))
        output = _plain(result)
    except seam.InvoiceError as exc:  # the seam refused the answer: a record it would not send
        output = {"error": str(exc)}
    except Exception as exc:  # a crash is a failed run, still paid for
        exc.cost, exc.calls = spent["cost"], max(spent["calls"], 1)
        raise
    return {"output": output, "calls": spent["calls"], "cost": spent["cost"],
            "seconds": time.perf_counter() - start}
