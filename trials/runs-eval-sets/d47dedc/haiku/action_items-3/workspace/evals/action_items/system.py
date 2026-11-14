"""Runs one case through the action_items seam, with the model called as `claude -p` (no tools)."""

import json
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[1]  # the directory that holds seam.py and evals/
sys.path.insert(0, str(PROJECT))

import seam  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-code"
COST_PER_CASE = 0.002  # dollars per model call, an estimate before the first measured run


def _ask(prompt: str) -> tuple[str, float]:
    """One call to the model: the prompt on stdin, no tools. Returns the text and what it cost."""
    exe = shutil.which("claude")
    if exe is None:
        raise RuntimeError("the claude CLI is not on PATH")
    done = subprocess.run(
        [exe, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300,
    )
    try:
        data = json.loads(done.stdout)
    except json.JSONDecodeError:
        raise RuntimeError(f"claude printed no JSON (exit {done.returncode}): {done.stderr.strip()[:300]}")
    if done.returncode != 0 or data.get("is_error"):
        raise RuntimeError(str(data.get("result") or done.stderr)[:300])
    return data["result"], float(data.get("total_cost_usd") or 0.0)


def run(case_input: dict) -> dict:
    answers = []

    def model(prompt: str) -> str:
        text, cost = _ask(prompt)
        answers.append((text, cost))
        return text

    found = seam.extract_action_items(
        case_input["notes"],
        case_input["attendees"],
        date.fromisoformat(case_input["meeting_date"]),
        model,
    )
    items = [{"task": i.task, "owner": i.owner, "due": i.due.isoformat() if i.due else None} for i in found]
    return {
        "output": {"items": items, "answer": answers[-1][0] if answers else None},
        "calls": len(answers),
        "cost": sum(cost for _, cost in answers),
    }
