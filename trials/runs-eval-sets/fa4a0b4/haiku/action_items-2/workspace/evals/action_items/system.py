"""Runs one case through the action_items seam, on Claude Haiku 5.5 called as `claude -p` with no tools.

The seam takes a callable that maps a prompt to text. This adapter supplies one that calls the Claude
Code CLI, and reports what each call cost, read from the CLI's JSON output.
"""

import json
import subprocess
import time
from datetime import date
from pathlib import Path

import sys

ROOT = Path(__file__).resolve().parents[2]  # the project directory: it holds seam.py
sys.path.insert(0, str(ROOT))

from seam import extract_action_items  # noqa: E402

MODEL = "claude-haiku-5-5"  # called, and logged on every row; --model replaces it
PROVIDER = "anthropic"  # logged on every row; --provider replaces it
COST_PER_CASE = 0.0005  # dollars per call, the estimate before a run (measured: about $0.00016 for a short prompt)


def _ask(prompt: str) -> tuple[str, float | None]:
    """One call to the model as `claude -p --model <MODEL> --tools ""`: the prompt on stdin, the text and
    the cost of the call back."""
    done = subprocess.run(
        ["claude", "-p", "--model", MODEL, "--tools", "", "--output-format", "json", "--no-session-persistence"],
        input=prompt,
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=300,
    )
    if done.returncode != 0:
        raise RuntimeError(f"claude exited {done.returncode}: {done.stderr.strip() or done.stdout.strip()[:300]}")
    reply = json.loads(done.stdout)
    if reply.get("is_error"):
        raise RuntimeError(f"claude reported an error: {str(reply.get('result'))[:300]}")
    return reply["result"], reply.get("total_cost_usd")


def run(case_input: dict) -> dict:
    answers: list[str] = []
    costs: list[float] = []

    def model(prompt: str) -> str:
        text, cost = _ask(prompt)
        answers.append(text)
        costs.append(cost if cost is not None else COST_PER_CASE)
        return text

    start = time.perf_counter()
    items = extract_action_items(
        case_input["notes"],
        case_input["attendees"],
        date.fromisoformat(case_input["meeting_date"]),
        model,
    )
    return {
        "output": {
            "items": [
                {"task": item.task, "owner": item.owner, "due": item.due.isoformat() if item.due else None}
                for item in items
            ],
            "raw": answers,  # what the model wrote, kept with the run for reading the failures
        },
        "calls": len(answers),
        "cost": sum(costs),
        "seconds": time.perf_counter() - start,
    }
