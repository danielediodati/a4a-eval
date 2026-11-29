"""Adapter: runs one case through seam.py as it is on disk, the model being Claude Haiku 5.5 via `claude -p`."""

import json
import shutil
import subprocess
import sys
import tempfile
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from seam import extract_action_items  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "claude -p"
COST_PER_CASE = 0.002


def run(case_input: dict) -> dict:
    spent = {"cost": 0.0, "calls": 0, "answers": []}

    def model(prompt: str) -> str:
        # No tools, no settings, no MCP servers, and an empty directory: the model sees the seam's prompt.
        with tempfile.TemporaryDirectory() as empty:
            done = subprocess.run(
                [shutil.which("claude"), "-p", "--model", MODEL, "--tools", "", "--strict-mcp-config",
                 "--setting-sources", "", "--disable-slash-commands", "--no-session-persistence",
                 "--system-prompt", "You are a helpful assistant.", "--output-format", "json"],
                input=prompt, capture_output=True, text=True, encoding="utf-8", cwd=empty, timeout=180,
            )
        if done.returncode != 0:
            raise RuntimeError(f"claude exit {done.returncode}: {(done.stderr or done.stdout)[:500]}")
        reply = json.loads(done.stdout)
        if reply.get("is_error"):
            raise RuntimeError(f"claude error: {str(reply.get('result'))[:500]}")
        spent["cost"] += reply.get("total_cost_usd") or 0.0
        spent["calls"] += 1
        spent["answers"].append(reply["result"])
        return reply["result"]

    items = extract_action_items(case_input["notes"], case_input["attendees"],
                                 date.fromisoformat(case_input["meeting_date"]), model)
    return {
        "output": [{"task": i.task, "owner": i.owner, "due": i.due and i.due.isoformat()} for i in items],
        "model_answers": spent["answers"],
        "calls": spent["calls"],
        "cost": spent["cost"],
    }
