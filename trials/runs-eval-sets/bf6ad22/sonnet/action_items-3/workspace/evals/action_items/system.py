"""Runs one case through the action_items seam, with Claude Haiku 5.5 as its model."""

import json
import shutil
import subprocess
import sys
import tempfile
import threading
from datetime import date
from pathlib import Path

MODEL = "claude-haiku-5-5"
PROVIDER = "anthropic"
COST_PER_CASE = 0.0006

_ROOT = Path(__file__).resolve().parents[2]  # the directory that holds seam.py and evals/
_CLAUDE = shutil.which("claude") or "claude"


def _call_model(prompt: str, spent: list) -> str:
    """`claude -p --model <MODEL>` with no tools; the prompt goes in on stdin."""
    command = [_CLAUDE, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"]
    last = ""
    for _ in range(2):  # one retry of the transport only; the seam itself makes one call
        with tempfile.TemporaryDirectory() as cwd:
            try:
                done = subprocess.run(command, input=prompt, capture_output=True, text=True,
                                      encoding="utf-8", cwd=cwd, timeout=90)
            except subprocess.TimeoutExpired:
                last = "claude -p timed out"
                continue
        try:
            data = json.loads(done.stdout)
        except ValueError:
            last = done.stderr.strip() or done.stdout.strip() or f"exit {done.returncode}"
            continue
        spent.append(float(data.get("total_cost_usd") or 0.0))
        if data.get("is_error"):
            last = str(data.get("result"))
            continue
        return data.get("result") or ""
    raise RuntimeError(f"claude -p failed: {last[:300]}")


def run(case_input: dict) -> dict:
    if str(_ROOT) not in sys.path:
        sys.path.insert(0, str(_ROOT))
    from seam import extract_action_items

    spent: list = []
    calls = []

    def model(prompt: str) -> str:
        calls.append(1)
        return _call_model(prompt, spent)

    try:
        items = extract_action_items(
            case_input["notes"], case_input["attendees"],
            date.fromisoformat(case_input["meeting_date"]), model)
    except Exception as exc:
        exc.cost, exc.calls = sum(spent) or COST_PER_CASE, len(calls) or 1
        raise
    return {
        "output": [{"task": i.task, "owner": i.owner, "due": i.due.isoformat() if i.due else None}
                   for i in items],
        "calls": len(calls),
        "cost": sum(spent) if spent else COST_PER_CASE,
    }
