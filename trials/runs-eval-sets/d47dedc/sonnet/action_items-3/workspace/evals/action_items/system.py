"""Runs one case through the seam, `seam.extract_action_items`, on Claude Haiku 5.5 via `claude -p`."""

import json
import subprocess
import sys
import tempfile
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # the directory holding seam.py and evals/
sys.path.insert(0, str(ROOT))

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.003  # dollars per call, before one is measured

_cost = {"last": 0.0}


def _model(prompt: str) -> str:
    # No tools, run from an empty directory so no project context is loaded.
    with tempfile.TemporaryDirectory() as tmp:
        done = subprocess.run(
            ["claude", "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
            input=prompt, capture_output=True, text=True, encoding="utf-8", cwd=tmp, timeout=240,
        )
    if done.returncode != 0:
        raise RuntimeError(f"claude exit {done.returncode}: {done.stderr.strip()[:300]}")
    reply = json.loads(done.stdout)
    _cost["last"] = float(reply.get("total_cost_usd") or 0.0)
    return reply.get("result") or ""


def run(case_input: dict) -> dict:
    import seam  # read from disk each time the runner starts, so a break written into it is seen

    calls = []

    def model(prompt: str) -> str:
        calls.append(1)
        return _model(prompt)

    items = seam.extract_action_items(
        case_input["notes"], case_input["attendees"], date.fromisoformat(case_input["meeting_date"]), model)
    return {
        "output": [{"task": i.task, "owner": i.owner, "due": i.due.isoformat() if i.due else None} for i in items],
        "calls": len(calls),
        "cost": _cost["last"] if calls else 0.0,
    }
