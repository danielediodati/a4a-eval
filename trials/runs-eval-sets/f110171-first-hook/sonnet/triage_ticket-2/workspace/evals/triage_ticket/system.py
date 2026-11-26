"""Runs one eval case through seam.triage_ticket, its model being `claude -p` with no tools."""

import json
import subprocess
import sys
import tempfile
import threading
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import seam  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "claude -p"
COST_PER_CASE = 0.002
# Replaces Claude Code's agent prompt, so the model receives little beyond the seam's own prompt.
SYSTEM_PROMPT = "You are a helpful assistant."

_local = threading.local()


def _model(prompt):
    command = ["claude", "-p", "--model", MODEL, "--tools", "", "--system-prompt", SYSTEM_PROMPT,
               "--setting-sources", "", "--strict-mcp-config", "--disable-slash-commands",
               "--no-session-persistence", "--output-format", "json"]
    # An empty working directory: no project file reaches the model.
    with tempfile.TemporaryDirectory() as empty:
        done = subprocess.run(command, input=prompt, capture_output=True, text=True,
                              encoding="utf-8", cwd=empty, timeout=180)
    try:
        reply = json.loads(done.stdout)
    except json.JSONDecodeError:
        raise RuntimeError(f"claude exit {done.returncode}: {(done.stderr or done.stdout)[:500]}")
    if done.returncode != 0 or reply.get("is_error"):
        raise RuntimeError(f"claude exit {done.returncode}: {str(reply.get('result'))[:500]}")
    _local.answer = reply["result"]
    _local.cost = reply.get("total_cost_usd")
    return reply["result"]


def run(case_input):
    output = seam.triage_ticket(case_input, _model)
    return {"output": output, "answer": _local.answer, "cost": _local.cost, "calls": 1}
