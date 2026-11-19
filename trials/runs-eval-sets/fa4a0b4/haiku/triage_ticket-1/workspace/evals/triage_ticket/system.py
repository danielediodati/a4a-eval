"""Adapter: runs one ticket through the seam, triage_ticket, on claude-haiku-5-5 via the claude CLI with no tools.

The seam's `model` is a callable taking a prompt and returning text: here, one `claude -p` call per prompt.
"""

import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # the project holding seam.py: evals/<seam>/system.py
sys.path.insert(0, str(ROOT))
from seam import triage_ticket  # noqa: E402

MODEL = "claude-haiku-5-5"  # read when run() calls; --model replaces it
PROVIDER = "anthropic (claude CLI, no tools)"
# Measured on a probe call: $0.0002. The runner uses the cost of this model's last run when there is one.
COST_PER_CASE = 0.0003


def ask(prompt: str) -> tuple[str, float]:
    """One call to the model: the prompt on stdin, the answer and what it cost back."""
    claude = shutil.which("claude")
    if claude is None:
        raise RuntimeError("the claude CLI is not on PATH")
    done = subprocess.run(
        [claude, "-p", "--model", MODEL, "--tools", "", "--no-session-persistence", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180,
    )
    if done.returncode != 0:
        raise RuntimeError(f"claude exited {done.returncode}: {done.stderr.strip()[:300]}")
    data = json.loads(done.stdout)
    if data.get("is_error"):
        raise RuntimeError(f"claude reported an error: {str(data.get('result'))[:300]}")
    return data["result"], float(data.get("total_cost_usd") or 0.0)


def run(case_input: dict) -> dict:
    answers, cost = [], 0.0

    def model(prompt: str) -> str:
        nonlocal cost
        text, paid = ask(prompt)
        answers.append(text)
        cost += paid
        return text

    start = time.perf_counter()
    output = triage_ticket(case_input["ticket"], model)
    return {
        "output": output,      # what the seam returns
        "raw": answers,        # what the model said, call by call: the summary is read from here
        "calls": len(answers),
        "cost": cost,
        "seconds": time.perf_counter() - start,
    }
