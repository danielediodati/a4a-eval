"""Runs one case through the real seam, `seam.extract_action_items`, on Claude Haiku 5.5.

The model is called as `claude -p --model claude-haiku-5-5` with no tools, the prompt on stdin.
"""

import dataclasses
import shutil
import subprocess
import sys
import tempfile
from datetime import date
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import seam  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.0  # not measured: the claude CLI was not run while the set was written


def _call_model(prompt: str) -> str:
    exe = shutil.which("claude")
    if exe is None:
        raise RuntimeError("the claude CLI is not on PATH")
    done = subprocess.run(
        [exe, "-p", "--model", MODEL, "--tools", ""],
        input=prompt, capture_output=True, text=True, encoding="utf-8",
        cwd=tempfile.gettempdir(), timeout=300,
    )
    if done.returncode != 0:
        raise RuntimeError(f"claude exited {done.returncode}: {done.stderr.strip()[:300]}")
    return done.stdout


def run(case_input: dict) -> dict:
    calls = []

    def model(prompt: str) -> str:
        calls.append(prompt)  # the seam makes one call, no retry: a second one is counted, not hidden
        return _call_model(prompt)

    items = seam.extract_action_items(
        case_input["notes"],
        case_input["attendees"],
        date.fromisoformat(case_input["meeting_date"]),
        model,
    )
    rows = []
    for item in items:
        row = dataclasses.asdict(item)
        row["due"] = row["due"].isoformat() if row["due"] else None
        rows.append(row)
    return {"output": {"items": rows, "calls": len(calls)}}
