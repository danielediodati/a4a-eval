"""Runs one case through the action_items seam. The seam's model is Claude Haiku 5.5, called as
`claude -p` with no tools; the seam's own code (extract_action_items) is run as it is on disk."""

import json
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # the project root, where seam.py is
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from seam import extract_action_items  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "anthropic"
COST_PER_CASE = 0.001  # dollars per model call, the estimate before a run


def _call(prompt: str, spent: dict) -> str:
    done = subprocess.run(
        ["claude", "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300,
    )
    if done.returncode != 0:
        raise RuntimeError(f"claude exit {done.returncode}: {done.stderr.strip()[:300]}")
    data = json.loads(done.stdout)
    if data.get("is_error"):
        raise RuntimeError(f"claude error: {data.get('result')}")
    usage = data.get("usage") or {}
    spent["cost"] += data.get("total_cost_usd") or 0.0
    spent["calls"] += 1
    spent["tokens"] += (usage.get("input_tokens") or 0) + (usage.get("output_tokens") or 0)
    return data.get("result") or ""


def run(case_input: dict) -> dict:
    spent = {"cost": 0.0, "calls": 0, "tokens": 0}
    items = extract_action_items(
        case_input["notes"],
        list(case_input["attendees"]),
        date.fromisoformat(case_input["meeting_date"]),
        lambda prompt: _call(prompt, spent),
    )
    return {
        "output": [{"task": i.task, "owner": i.owner, "due": i.due.isoformat() if i.due else None}
                   for i in items],
        "calls": spent["calls"],
        "tokens": spent["tokens"],
        "cost": spent["cost"],
    }
