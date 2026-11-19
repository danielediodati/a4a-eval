"""Runs one case through triage_ticket, the model being Claude Haiku 5.5 through `claude -p`, no tools."""
import json
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import seam  # noqa: E402  (read from disk on each start, so a break written into it reaches the model)

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.001


def run(case_input: dict) -> dict:
    spent = {"cost": 0.0, "calls": 0}

    def model(prompt: str) -> str:
        spent["calls"] += 1
        done = subprocess.run(
            [shutil.which("claude") or "claude", "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
            input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180,
        )
        if done.returncode != 0:
            raise RuntimeError(f"claude failed: {done.stderr[:300]}")
        data = json.loads(done.stdout)
        spent["cost"] += data.get("total_cost_usd", 0.0) or 0.0
        return data.get("result", "")

    out = seam.triage_ticket(dict(case_input), model)
    return {"output": out, "calls": spent["calls"], "cost": spent["cost"]}
