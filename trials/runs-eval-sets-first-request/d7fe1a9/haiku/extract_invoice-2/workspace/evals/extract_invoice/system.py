"""The extract_invoice seam: one case through seam.extract_invoice, with the model called as `claude -p`.

The model is the seam's only callable. It is called with no tools, as the charter's budget requires,
and every call is counted: the grader checks that an invoice cost one call, or none when refused.
"""

import json
import shutil
import subprocess
import sys
import time
from datetime import date
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # the project: seam.py sits beside evals/
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from seam import InvoiceError, extract_invoice  # noqa: E402

MODEL = "claude-haiku-5-5"  # called, and logged on every row; --model replaces it
PROVIDER = "anthropic"      # the claude CLI, print mode, no tools
COST_PER_CASE = 0.01        # dollars per call, the estimate before a run; a measured cost replaces it after one
TIMEOUT_SECONDS = 180

CLAUDE = shutil.which("claude") or "claude"


class ClaudeError(RuntimeError):
    """claude -p did not answer with a result."""


def _ask(prompt):
    """One call to claude -p with no tools. Returns the answer text, its cost in dollars and its tokens."""
    command = [CLAUDE, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"]
    proc = subprocess.run(command, input=prompt, capture_output=True, text=True, encoding="utf-8",
                          timeout=TIMEOUT_SECONDS)
    try:
        reply = json.loads(proc.stdout)
    except ValueError:
        raise ClaudeError(f"claude printed no JSON (exit {proc.returncode}): {proc.stderr.strip()[:300]}") from None
    if proc.returncode != 0 or reply.get("is_error"):
        raise ClaudeError(f"claude failed (exit {proc.returncode}): {str(reply.get('result'))[:300]}")
    usage = reply.get("usage") or {}
    tokens = sum(int(usage.get(key) or 0) for key in (
        "input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens"))
    return reply.get("result") or "", float(reply.get("total_cost_usd") or 0.0), tokens


def _plain(value):
    """The record as plain JSON values: Decimal and date become strings."""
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
    """Run one invoice through the seam. The output is the record, or the InvoiceError it raised."""
    calls, answers = [], []

    def model(prompt):
        answer, cost, tokens = _ask(prompt)
        calls.append((cost, tokens))
        answers.append(answer)
        return answer

    start = time.perf_counter()
    try:
        output = {"record": _plain(extract_invoice(case_input["text"], model))}
    except InvoiceError as exc:
        output = {"error": str(exc)}
    return {
        "output": output,
        "calls": len(calls),
        "answers": answers,  # what the model said, so a failure can be read without paying again
        "cost": sum(cost for cost, _ in calls),
        "tokens": sum(tokens for _, tokens in calls),
        "seconds": time.perf_counter() - start,
    }
