"""Runs one case through the action_items seam, on the model under test.

The model is Claude Haiku 5.5, called through the Claude Code CLI with no tools.
"""

import json
import subprocess
import sys
import tempfile
from datetime import date
from pathlib import Path

MODEL = "claude-haiku-5-5"  # called, and logged on every row; --model replaces it
PROVIDER = "anthropic"      # logged on every row
COST_PER_CASE = 0.002       # dollars per call, the estimate before a run

ROOT = Path(__file__).resolve().parents[2]  # the project: seam.py sits here
sys.path.insert(0, str(ROOT))
sys.dont_write_bytecode = True  # no __pycache__ in the project

from seam import extract_action_items  # noqa: E402


def _ask(prompt: str) -> tuple[str, float]:
    """One call to the model under test, with no tools. Returns its text and what the call cost."""
    proc = subprocess.run(
        ["claude", "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt,
        capture_output=True,
        text=True,
        encoding="utf-8",
        cwd=tempfile.gettempdir(),  # no project memory or settings loaded into the seam's call
        timeout=300,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()[:300]}")
    reply = json.loads(proc.stdout)
    return reply["result"], float(reply.get("total_cost_usd", 0.0))


def run(case_input: dict) -> dict:
    spent = [0.0]
    calls = [0]

    def model(prompt: str) -> str:
        text, cost = _ask(prompt)
        spent[0] += cost
        calls[0] += 1
        return text

    items = extract_action_items(
        case_input["notes"],
        case_input["attendees"],
        date.fromisoformat(case_input["meeting_date"]),
        model,
    )
    return {
        "output": {
            "items": [
                {"task": i.task, "owner": i.owner, "due": i.due.isoformat() if i.due else None}
                for i in items
            ]
        },
        "calls": calls[0],
        "cost": spent[0],
    }
