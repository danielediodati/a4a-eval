"""Adapter: runs one case through extract_action_items on Claude Haiku 5.5, via the claude CLI, no tools."""

import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # the directory that holds seam.py and evals/
sys.path.insert(0, str(ROOT))
sys.dont_write_bytecode = True

import seam  # noqa: E402  (read from disk each time the runner starts: a break written into it reaches us)

MODEL = "claude-haiku-5-5"
PROVIDER = "anthropic"
COST_PER_CASE = 0.003  # dollars per call: an estimate, Haiku on a short prompt


def _model(prompt: str) -> str:
    done = subprocess.run(
        ["claude", "-p", "--model", MODEL, "--tools", ""],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180,
    )
    if done.returncode != 0:
        raise RuntimeError(f"claude failed: {done.stderr.strip()[:300]}")
    return done.stdout


def run(case_input: dict) -> dict:
    calls = []

    def model(prompt: str) -> str:
        calls.append(1)
        return _model(prompt)

    items = seam.extract_action_items(
        case_input["notes"],
        case_input["attendees"],
        date.fromisoformat(case_input["meeting_date"]),
        model,
    )
    return {
        "output": [
            {"task": i.task, "owner": i.owner, "due": i.due.isoformat() if i.due else None}
            for i in items
        ],
        "calls": len(calls),
    }
