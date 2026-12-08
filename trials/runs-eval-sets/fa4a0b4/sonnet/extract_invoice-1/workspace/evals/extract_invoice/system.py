"""Runs one case through the real seam: seam.extract_invoice, on Claude Haiku 5.5 via `claude -p`, no tools."""

import json
import subprocess
import sys
import tempfile
import time
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT))
import seam  # noqa: E402  (read from disk at each start, so a break written into it reaches the run)

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.0005  # dollars per call, measured on one call; the runner uses the cost each call reports

_last = {}


def _call_model(prompt):
    """The seam's `model`: `claude -p --model <MODEL>` with no tools, the prompt on stdin."""
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as cwd:  # nothing of this project's context reaches the model
        done = subprocess.run(
            ["claude", "-p", "--model", MODEL, "--tools", "", "--output-format", "json",
             "--no-session-persistence"],
            input=prompt, capture_output=True, text=True, encoding="utf-8", cwd=cwd, timeout=180)
    if done.returncode != 0:
        raise RuntimeError(f"claude exited {done.returncode}: {done.stderr.strip()[:300]}")
    reply = json.loads(done.stdout)
    _last["cost"] = reply.get("total_cost_usd")
    if reply.get("is_error"):
        raise RuntimeError(f"claude error: {str(reply.get('result'))[:300]}")
    return reply["result"]


def _plain(result):
    """The seam's dict as JSON-able text values."""
    return {
        **{k: (v.isoformat() if k == "issue_date" else str(v)) for k, v in result.items() if k != "lines"},
        "lines": [{k: (v if k == "description" else str(v)) for k, v in line.items()} for line in result["lines"]],
    }


def run(case_input):
    start = time.perf_counter()
    cost_box = {}
    calls = 0

    def model(prompt):
        nonlocal calls
        calls += 1
        out = _call_model(prompt)
        cost_box["cost"] = _last.get("cost")
        return out

    try:
        output = _plain(seam.extract_invoice(case_input["text"], model))
    except seam.InvoiceError as exc:
        output = {"error": str(exc)}
    answer = {"output": output, "calls": calls, "seconds": time.perf_counter() - start}
    if cost_box.get("cost") is not None:
        answer["cost"] = float(cost_box["cost"])
    return answer
