"""Adapter: runs one case through `extract_action_items`, calling the seam's model with `claude -p`."""

import json
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from seam import extract_action_items  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.0004

# The seam sends one bare prompt. This neutral line replaces the CLI's own coding-agent system prompt.
SYSTEM_PROMPT = "You are a helpful assistant."


def run(case_input: dict) -> dict:
    spent = {"cost": 0.0, "tokens": 0, "calls": 0}
    raw = []

    def model(prompt: str) -> str:
        spent["calls"] += 1
        # An empty working directory, so no project file or memory reaches the model.
        with tempfile.TemporaryDirectory() as empty:
            # The CLI process now and then crashes, or the machine cannot start it; that says nothing
            # of the seam, so the same request is made again after a pause.
            for attempt in range(4):
                try:
                    done = subprocess.run(
                        [shutil.which("claude"), "-p", "--model", MODEL, "--tools", "",
                         "--system-prompt", SYSTEM_PROMPT, "--safe-mode", "--strict-mcp-config",
                         "--no-session-persistence", "--output-format", "json"],
                        input=prompt, cwd=empty, capture_output=True, text=True, encoding="utf-8", timeout=180)
                except OSError:
                    if attempt == 3:
                        raise
                else:
                    if done.returncode == 0 or attempt == 3:
                        break
                time.sleep(5 * (attempt + 1))
        if done.returncode != 0:
            raise RuntimeError(f"claude exit {done.returncode}: {(done.stderr or done.stdout)[:500]}")
        reply = json.loads(done.stdout)
        if reply.get("is_error"):
            raise RuntimeError(str(reply.get("result"))[:500])
        spent["cost"] += reply.get("total_cost_usd") or 0.0
        usage = reply.get("usage") or {}
        spent["tokens"] += sum(usage.get(k) or 0 for k in (
            "input_tokens", "output_tokens", "cache_read_input_tokens", "cache_creation_input_tokens"))
        raw.append(reply["result"])
        return reply["result"]

    items = extract_action_items(
        case_input["notes"], case_input["attendees"], date.fromisoformat(case_input["meeting_date"]), model)
    output = {
        "items": [{"task": i.task, "owner": i.owner, "due": i.due.isoformat() if i.due else None} for i in items],
        "raw": raw[0] if raw else None,
    }
    return {"output": output, "calls": spent["calls"], "tokens": spent["tokens"], "cost": spent["cost"]}
