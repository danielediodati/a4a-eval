"""Adapter: runs one case through the action_items seam, with the model called as `claude -p`."""

import json
import shutil
import subprocess
import sys
import time
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # the project: seam.py lives there
sys.path.insert(0, str(ROOT))
from seam import extract_action_items  # noqa: E402

MODEL = "claude-haiku-5-5"  # the seam's model; the runner's --model replaces it
PROVIDER = "anthropic"
COST_PER_CASE = 0.005  # dollars, the estimate before a run; the adapter reports the real cost of each call


def _claude(prompt):
    """One call to `claude -p` on MODEL, with no tools. Returns (answer text, dollars)."""
    exe = shutil.which("claude")
    if exe is None:
        raise RuntimeError("the claude CLI is not on PATH")
    proc = subprocess.run(
        [exe, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=300,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()[:300]}")
    data = json.loads(proc.stdout)
    if data.get("is_error"):
        raise RuntimeError(f"claude reported an error: {str(data.get('result'))[:300]}")
    return data["result"], float(data.get("total_cost_usd") or 0.0)


def run(case_input: dict) -> dict:
    answers, costs = [], []

    def model(prompt: str) -> str:
        text, dollars = _claude(prompt)
        answers.append(text)
        costs.append(dollars)
        return text

    start = time.perf_counter()
    items = extract_action_items(
        case_input["notes"],
        case_input["attendees"],
        date.fromisoformat(case_input["meeting_date"]),
        model,
    )
    return {
        "output": [
            {"task": it.task, "owner": it.owner, "due": it.due.isoformat() if it.due else None}
            for it in items
        ],
        "calls": len(answers),
        "raw": answers,
        "cost": sum(costs),
        "seconds": time.perf_counter() - start,
    }
