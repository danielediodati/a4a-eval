"""Runs one case through the real seam: seam.extract_action_items, on Claude Haiku 5.5 via the claude CLI."""

import json
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import date
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[2]  # the directory that holds seam.py and evals/
sys.path.insert(0, str(PROJECT))

import seam  # noqa: E402  (read from disk each time the runner starts, so a break reaches it)

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.003

CLAUDE = shutil.which("claude") or "claude"


def run(case_input: dict) -> dict:
    spent = {"cost": 0.0, "calls": 0, "tokens": 0}

    def model(prompt: str) -> str:
        spent["calls"] += 1
        with tempfile.TemporaryDirectory() as cwd:  # no project memory or settings leak into the call
            done = subprocess.run(
                [CLAUDE, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
                input=prompt, capture_output=True, text=True, encoding="utf-8", cwd=cwd, timeout=180,
            )
        if done.returncode != 0:
            raise RuntimeError(f"claude exited {done.returncode}: {done.stderr.strip()[:300]}")
        data = json.loads(done.stdout)
        if data.get("is_error"):
            raise RuntimeError(f"claude error: {str(data.get('result'))[:300]}")
        spent["cost"] += data.get("total_cost_usd") or 0.0
        usage = data.get("usage") or {}
        spent["tokens"] += (usage.get("input_tokens") or 0) + (usage.get("output_tokens") or 0)
        return data["result"]

    start = time.perf_counter()
    try:
        items = seam.extract_action_items(
            case_input["notes"], case_input["attendees"], date.fromisoformat(case_input["meeting_date"]), model)
    except Exception as exc:
        exc.cost, exc.calls = spent["cost"] or COST_PER_CASE, spent["calls"] or 1
        raise
    return {
        "output": [{"task": i.task, "owner": i.owner, "due": i.due.isoformat() if i.due else None} for i in items],
        "calls": spent["calls"], "cost": spent["cost"], "tokens": spent["tokens"],
        "seconds": time.perf_counter() - start,
    }
