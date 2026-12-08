"""Adapter: runs one action_items case through seam.extract_action_items, its model being `claude -p`.

The seam's model is Claude Haiku 5.5, called through the Claude Code CLI with no tools. One case is
one call to the model, which the seam makes itself; the adapter counts the calls so the grader can
check the charter's budget line.
"""

from __future__ import annotations

import json
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # evals/action_items/system.py -> the project root
sys.path.insert(0, str(ROOT))
from seam import extract_action_items  # noqa: E402

MODEL = "claude-haiku-5-5"  # called, and logged on every row; --model replaces it
PROVIDER = "claude-cli"  # logged on every row
COST_PER_CASE = 0.002  # dollars per call, the estimate before a run (a measured call costs well under a cent)


def _ask_claude(prompt: str, model: str) -> tuple[str, float]:
    """One call to Claude through `claude -p`, no tools. Returns the answer and what the call cost."""
    proc = subprocess.run(
        ["claude", "-p", "--model", model, "--tools", "", "--no-session-persistence", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=300,
    )
    try:
        data = json.loads(proc.stdout)
    except (json.JSONDecodeError, TypeError):
        raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()[:300]}")
    if proc.returncode != 0 or data.get("is_error"):
        raise RuntimeError(f"claude error: {str(data.get('result', proc.stderr))[:300]}")
    return data["result"], float(data.get("total_cost_usd") or 0.0)


def run(case_input: dict) -> dict:
    """case_input: {"notes": str, "attendees": [str], "meeting_date": "YYYY-MM-DD"}."""
    calls: list[tuple[str, float]] = []

    def model(prompt: str) -> str:
        answer, cost = _ask_claude(prompt, MODEL)  # MODEL is read at call time: --model sets it first
        calls.append((answer, cost))
        return answer

    items = extract_action_items(
        case_input["notes"],
        case_input["attendees"],
        date.fromisoformat(case_input["meeting_date"]),
        model,
    )
    return {
        "output": [
            {"task": item.task, "owner": item.owner, "due": item.due.isoformat() if item.due else None}
            for item in items
        ],
        "raw": calls[-1][0] if calls else None,  # the model's answer, for the grader's checks on it
        "calls": len(calls),
        "cost": sum(cost for _, cost in calls),
    }
