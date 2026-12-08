"""Adapter: one case through the real seam, its model being `claude -p` with no tools."""

import json
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import date
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT))

from seam import extract_action_items  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.002  # dollars per call, the estimate before a first run


def run(case_input: dict) -> dict:
    spent = {"cost": 0.0, "calls": 0, "tokens": 0, "raw": None}

    def model(prompt: str) -> str:
        # Run in an empty directory, with no tools, customisations or agent system prompt,
        # so that the model sees the seam's prompt and nothing of this machine.
        command = [shutil.which("claude"), "-p", "--model", MODEL, "--tools", "",
                   "--system-prompt", "You are a helpful assistant.", "--safe-mode",
                   "--strict-mcp-config", "--no-session-persistence", "--output-format", "json"]
        with tempfile.TemporaryDirectory() as empty:
            done = subprocess.run(command, input=prompt, cwd=empty, capture_output=True,
                                  text=True, encoding="utf-8", timeout=180)
        try:
            reply = json.loads(done.stdout)
        except ValueError:
            raise RuntimeError(f"claude exit {done.returncode}: {done.stderr.strip()[:300]}")
        if done.returncode != 0 or reply.get("is_error"):
            raise RuntimeError(f"claude: {str(reply.get('result'))[:300]}")
        usage = reply.get("usage") or {}
        spent["calls"] += 1
        spent["cost"] += reply.get("total_cost_usd") or COST_PER_CASE
        spent["tokens"] += sum(usage.get(k) or 0 for k in (
            "input_tokens", "output_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"))
        spent["raw"] = reply["result"]
        return reply["result"]

    start = time.perf_counter()
    items = extract_action_items(
        notes=case_input["notes"],
        attendees=case_input["attendees"],
        meeting_date=date.fromisoformat(case_input["meeting_date"]),
        model=model,
    )
    output = {
        "items": [{"task": i.task, "owner": i.owner, "due": i.due.isoformat() if i.due else None}
                  for i in items],
        "raw": spent["raw"],  # for reading a failure; the grader does not use it
    }
    return {"output": output, "calls": spent["calls"], "tokens": spent["tokens"],
            "cost": spent["cost"], "seconds": time.perf_counter() - start}
