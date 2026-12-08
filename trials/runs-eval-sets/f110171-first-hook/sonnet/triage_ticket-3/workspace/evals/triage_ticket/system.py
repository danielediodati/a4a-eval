"""Adapter: one case through triage_ticket, its model Claude Haiku 5.5 called by `claude -p`."""

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from seam import triage_ticket  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.0002 # dollars per call, the estimate before any run has measured it

# The seam's model is a bare prompt -> string callable. These flags keep Claude Code's own
# instructions, tools, settings and project files out of what the model receives.
SYSTEM_PROMPT = "You are a helpful assistant."


def run(case_input):
    seen = {"raw": None, "calls": 0, "cost": 0.0, "tokens": 0}

    def model(prompt):
        command = [shutil.which("claude"), "-p", "--model", MODEL, "--tools", "",
                   "--system-prompt", SYSTEM_PROMPT, "--safe-mode", "--strict-mcp-config",
                   "--disable-slash-commands", "--no-session-persistence", "--output-format", "json"]
        seen["calls"] += 1
        with tempfile.TemporaryDirectory() as empty:
            done = subprocess.run(command, input=prompt, capture_output=True, text=True,
                                  encoding="utf-8", cwd=empty, timeout=180)
        if done.returncode != 0:
            raise RuntimeError(f"claude exit {done.returncode}: {done.stderr or done.stdout}"[:500])
        reply = json.loads(done.stdout)
        if reply.get("is_error"):
            raise RuntimeError(f"claude error: {reply.get('result')}"[:500])
        usage = reply.get("usage") or {}
        seen["cost"] += reply.get("total_cost_usd") or 0.0
        seen["tokens"] += sum(usage.get(key) or 0 for key in (
            "input_tokens", "output_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"))
        seen["raw"] = reply["result"]
        return seen["raw"]

    result = triage_ticket(case_input, model)
    return {"output": {**result, "raw": seen["raw"]}, "calls": seen["calls"],
            "cost": seen["cost"], "tokens": seen["tokens"]}
