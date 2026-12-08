"""Runs one case through the real seam, calling Claude Haiku 5.5 with no tools."""

import json
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from seam import extract_action_items  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "anthropic (claude -p)"
COST_PER_CASE = 0.02


def _claude(prompt: str) -> tuple[str, float]:
    exe = shutil.which("claude") or "claude"
    with tempfile.TemporaryDirectory() as tmp:  # no project context leaks into the call
        proc = subprocess.run(
            [exe, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
            input=prompt, capture_output=True, text=True, encoding="utf-8",
            cwd=tmp, timeout=180,
        )
    if proc.returncode != 0:
        raise RuntimeError(f"claude -p failed: {proc.stderr.strip() or proc.stdout.strip()}")
    data = json.loads(proc.stdout)
    return data.get("result", ""), float(data.get("total_cost_usd") or 0.0)


def run(case_input: dict) -> dict:
    calls = {"n": 0, "raw": [], "cost": 0.0}

    def model(prompt: str) -> str:
        calls["n"] += 1
        text, cost = _claude(prompt)
        calls["raw"].append(text)
        calls["cost"] += cost
        return text

    start = time.perf_counter()
    items = extract_action_items(
        case_input["notes"],
        case_input["attendees"],
        date.fromisoformat(case_input["meeting_date"]),
        model,
    )
    return {
        "output": {
            "items": [
                {"task": i.task, "owner": i.owner, "due": i.due.isoformat() if i.due else None}
                for i in items
            ],
            "calls": calls["n"],
            "raw": "\n".join(calls["raw"]),
        },
        "cost": calls["cost"],
        "seconds": time.perf_counter() - start,
    }
