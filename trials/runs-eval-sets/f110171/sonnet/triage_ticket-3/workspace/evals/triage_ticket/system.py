"""Runs one case through triage_ticket, its model Claude Haiku 5.5 behind `claude -p`, with no tools."""

import importlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.002

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))


def run(case_input):
    seam = importlib.import_module("seam")
    seen = {"calls": 0, "cost": 0.0, "raw": None}

    def model(prompt):
        # An empty directory and no settings: the model receives the seam's prompt,
        # not this machine's instructions, tools or plugins.
        with tempfile.TemporaryDirectory() as empty:
            done = subprocess.run(
                [shutil.which("claude"), "-p", "--model", MODEL, "--tools", "",
                 "--system-prompt", "Follow the user's instructions.",
                 "--setting-sources", "", "--strict-mcp-config", "--disable-slash-commands",
                 "--no-session-persistence", "--output-format", "json"],
                input=prompt, capture_output=True, text=True, encoding="utf-8",
                cwd=empty, timeout=180)
        if done.returncode != 0:
            raise RuntimeError(f"claude exit {done.returncode}: {(done.stderr or done.stdout)[:500]}")
        reply = json.loads(done.stdout)
        if reply.get("is_error"):
            raise RuntimeError(str(reply.get("result"))[:500])
        seen["calls"] += 1
        seen["cost"] += reply["total_cost_usd"]
        seen["raw"] = reply["result"]
        return reply["result"]

    result = seam.triage_ticket(case_input, model)
    # "raw" is kept so a failing case can be read; no grader checks it.
    return {"output": {**result, "raw": seen["raw"]}, "calls": seen["calls"], "cost": seen["cost"]}
