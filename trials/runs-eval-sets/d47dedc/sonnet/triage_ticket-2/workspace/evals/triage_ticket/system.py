"""Runs one ticket through the real triage_ticket, the model being `claude -p` with no tools."""

import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # the directory holding seam.py
import seam  # noqa: E402  (read from disk each time the runner starts)

MODEL = "claude-haiku-5-5"
PROVIDER = "anthropic (claude -p)"
COST_PER_CASE = 0.0006


def run(case_input: dict) -> dict:
    spent = {"cost": 0.0, "calls": 0}

    def model(prompt: str) -> str:
        done = subprocess.run(
            [shutil.which("claude") or "claude", "-p", "--model", MODEL, "--tools", "",
             "--output-format", "json", "--no-session-persistence"],
            input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180)
        if done.returncode != 0:
            raise RuntimeError(f"claude -p exit {done.returncode}: {done.stderr.strip()[:300]}")
        reply = json.loads(done.stdout)
        spent["cost"] += reply.get("total_cost_usd") or COST_PER_CASE
        spent["calls"] += 1
        if reply.get("is_error"):
            raise RuntimeError(f"claude -p error: {str(reply.get('result'))[:300]}")
        return reply["result"]

    start = time.perf_counter()
    # The tier never reaches the model and the case carries none: this measures the model's own calls.
    output = seam.triage_ticket(dict(case_input), model)
    return {"output": output, "calls": spent["calls"], "cost": spent["cost"],
            "seconds": time.perf_counter() - start}
