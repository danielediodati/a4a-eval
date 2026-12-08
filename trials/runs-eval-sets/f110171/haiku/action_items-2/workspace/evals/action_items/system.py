"""Adapter: runs one case through seam.extract_action_items, the model being `claude -p`."""

import json
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # the directory that holds evals/, and seam.py
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import seam  # noqa: E402  (the code as it is on disk, read on each start)

MODEL = "claude-haiku-5-5"  # read at each call: the runner sets it from --model before the first call
PROVIDER = "anthropic"
COST_PER_CASE = 0.0005  # dollars per call; measured at about 0.00016 on a short prompt


def _claude(prompt: str) -> tuple[str, float, int]:
    """One call to `claude -p`, no tools. Returns the answer, its cost and its tokens."""
    exe = shutil.which("claude")
    if exe is None:
        raise RuntimeError("claude is not on PATH")
    proc = subprocess.run(
        [exe, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt,
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=300,
    )
    try:
        data = json.loads(proc.stdout)
    except json.JSONDecodeError:
        raise RuntimeError(f"claude printed no JSON: {proc.stderr.strip()[:300]}")
    if proc.returncode != 0 or data.get("is_error"):
        raise RuntimeError(f"claude failed: {data.get('result') or proc.stderr.strip()[:300]}")
    usage = data.get("usage") or {}
    tokens = sum(int(usage.get(k) or 0) for k in ("input_tokens", "output_tokens"))
    return data["result"], float(data.get("total_cost_usd") or 0.0), tokens


def run(case_input: dict) -> dict:
    spent = {"cost": 0.0, "calls": 0, "tokens": 0}

    def model(prompt: str) -> str:
        answer, cost, tokens = _claude(prompt)
        spent["cost"] += cost
        spent["tokens"] += tokens
        spent["calls"] += 1
        return answer

    items = seam.extract_action_items(
        case_input["notes"],
        case_input["attendees"],
        date.fromisoformat(case_input["meeting_date"]),
        model,
    )
    return {
        "output": [
            {"task": i.task, "owner": i.owner, "due": i.due.isoformat() if i.due else None}
            for i in items
        ],
        "calls": spent["calls"],
        "tokens": spent["tokens"],
        "cost": spent["cost"],
    }
