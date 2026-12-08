"""The triage_ticket seam, run with Claude Haiku 5.5: one `claude -p` call per ticket, no tools."""

import json
import subprocess
import sys
import time
from pathlib import Path

# The seam lives at the project root: evals/<seam>/system.py is two directories below it.
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from seam import triage_ticket  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "anthropic (claude -p)"
COST_PER_CASE = 0.0005  # dollars per call, the estimate before a run has measured it (about 0.0002 measured)


def ask(prompt):
    """One call of the seam's model: the prompt on stdin, no tools, the reply as claude -p gives it."""
    done = subprocess.run(
        ["claude", "-p", "--model", MODEL, "--tools", "", "--output-format", "json", "--max-budget-usd", "0.05"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=300,
    )
    try:
        reply = json.loads(done.stdout)
    except json.JSONDecodeError:
        raise RuntimeError(f"claude -p gave no JSON (exit {done.returncode}): {done.stderr.strip()[:200]}")
    if done.returncode != 0 or reply.get("is_error"):
        raise RuntimeError(f"claude -p failed (exit {done.returncode}): {str(reply.get('result'))[:200]}")
    return reply


def run(case_input):
    """Triage one ticket through the seam. The output holds what the seam returned, and the raw answer."""
    replies = []

    def model(prompt):
        reply = ask(prompt)
        replies.append(reply)
        return reply["result"]

    start = time.perf_counter()
    result = triage_ticket(dict(case_input), model)
    return {
        "output": {"triage": result, "answer": replies[-1]["result"] if replies else None},
        "calls": len(replies),
        "seconds": time.perf_counter() - start,
        "cost": sum(r.get("total_cost_usd", 0.0) for r in replies),
    }
