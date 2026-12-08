"""Runs one case through the action_items seam, on Claude Haiku 5.5 via `claude -p`, no tools."""

import json
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # the project root, where seam.py is

import seam  # noqa: E402  (the seam as it is on disk)

MODEL = "claude-haiku-5-5"
PROVIDER = "anthropic (claude -p)"
COST_PER_CASE = 0.001  # dollars per call, measured ~0.0005 on a short prompt


def _call_claude(prompt: str, paid: list) -> str:
    exe = shutil.which("claude") or "claude"
    done = subprocess.run(
        [exe, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8",
        cwd=tempfile.gettempdir(), timeout=180,
    )
    if done.returncode != 0:
        raise RuntimeError(f"claude exited {done.returncode}: {done.stderr.strip()[:300]}")
    data = json.loads(done.stdout)
    if data.get("is_error"):
        raise RuntimeError(f"claude error: {str(data.get('result'))[:300]}")
    paid.append(data.get("total_cost_usd") or 0.0)
    return data["result"]


def run(case_input: dict) -> dict:
    paid, calls = [], []

    def model(prompt: str) -> str:
        calls.append(prompt)
        return _call_claude(prompt, paid)

    start = time.perf_counter()
    items = seam.extract_action_items(
        case_input["notes"],
        case_input["attendees"],
        date.fromisoformat(case_input["meeting_date"]),
        model,
    )
    output = [{"task": i.task, "owner": i.owner, "due": i.due.isoformat() if i.due else None} for i in items]
    return {"output": output, "calls": len(calls), "cost": sum(paid),
            "seconds": time.perf_counter() - start}
