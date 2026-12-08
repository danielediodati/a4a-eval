"""Runs one case through the real seam, `extract_action_items` in seam.py, on Claude Haiku 5.5."""

import json
import subprocess
import sys
import threading
from datetime import date
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT))

import seam  # noqa: E402  (read from disk each time the runner starts, so a break written into it reaches the model)

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.0005  # dollars per call, the estimate until a run measures it (measured: about $0.0003)

_local = threading.local()


def _model(prompt: str) -> str:
    """The seam's model: `claude -p`, no tools, the prompt on stdin, nothing else in its context."""
    done = subprocess.run(
        ["claude", "-p", "--model", MODEL, "--tools", "", "--output-format", "json",
         "--no-session-persistence", "--disable-slash-commands", "--setting-sources", "",
         "--strict-mcp-config", "--system-prompt", "You are a careful assistant. Answer exactly as asked."],
        input=prompt, capture_output=True, text=True, encoding="utf-8", cwd=str(PROJECT / "evals"),
        timeout=180,
    )
    if done.returncode != 0:
        raise RuntimeError(f"claude exited {done.returncode}: {done.stderr.strip()[:300]}")
    reply = json.loads(done.stdout)
    _local.cost = float(reply.get("total_cost_usd") or 0.0)
    if reply.get("is_error"):
        raise RuntimeError(f"claude error: {str(reply.get('result'))[:300]}")
    return reply["result"]


def run(case_input: dict) -> dict:
    _local.cost = 0.0
    try:
        items = seam.extract_action_items(
            case_input["notes"],
            case_input["attendees"],
            date.fromisoformat(case_input["meeting_date"]),
            _model,
        )
    except Exception as exc:
        exc.cost = _local.cost or COST_PER_CASE
        raise
    output = [{"task": i.task, "owner": i.owner, "due": i.due.isoformat() if i.due else None} for i in items]
    return {"output": output, "calls": 1, "cost": _local.cost or COST_PER_CASE}
