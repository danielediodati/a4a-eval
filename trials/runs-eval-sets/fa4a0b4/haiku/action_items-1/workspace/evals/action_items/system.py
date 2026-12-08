"""Runs one case through action_items' extract_action_items, with the model called via the claude CLI."""

import json
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[2]  # the directory holding evals/
sys.path.insert(0, str(PROJECT))
from seam import extract_action_items  # noqa: E402

MODEL = "claude-haiku-5-5"  # called, and logged on every row; --model replaces it
PROVIDER = "claude-cli"  # logged on every row
COST_PER_CASE = 0.001  # dollars per call, the estimate before a run


def _ask(prompt: str) -> tuple[str, float]:
    """One call to the model, with no tools. Returns its text and what the call cost."""
    exe = shutil.which("claude")
    if exe is None:
        raise RuntimeError("the claude CLI is not on PATH")
    done = subprocess.run(
        [exe, "-p", prompt, "--model", MODEL, "--tools", "", "--output-format", "json",
         "--max-budget-usd", "0.05"],
        capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300,
    )
    try:
        answer = json.loads(done.stdout)
    except json.JSONDecodeError:
        raise RuntimeError(f"claude printed no JSON (exit {done.returncode}): {done.stderr.strip()[:300]}")
    if done.returncode != 0 or answer.get("is_error"):
        raise RuntimeError(f"claude failed: {answer.get('result')}")
    return answer["result"], float(answer.get("total_cost_usd") or 0.0)


def run(case_input: dict) -> dict:
    spent = []

    def model(prompt: str) -> str:
        text, cost = _ask(prompt)
        spent.append(cost)
        return text

    try:
        items = extract_action_items(
            case_input["notes"],
            case_input["attendees"],
            date.fromisoformat(case_input["meeting_date"]),
            model,
        )
    except Exception as exc:  # a crash still has a cost: the runner counts it
        exc.cost, exc.calls = sum(spent), len(spent)
        raise
    output = [
        {"task": item.task, "owner": item.owner, "due": item.due.isoformat() if item.due else None}
        for item in items
    ]
    return {"output": output, "calls": len(spent), "cost": sum(spent)}
