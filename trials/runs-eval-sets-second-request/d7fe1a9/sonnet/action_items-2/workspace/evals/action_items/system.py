"""Runs one case through the real seam, `extract_action_items`, on Claude Haiku 5.5."""

import dataclasses
import json
import shutil
import subprocess
import sys
import tempfile
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from seam import extract_action_items  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "anthropic (claude -p, no tools)"
COST_PER_CASE = 0.0004


def _jsonable(value):
    return value.isoformat() if isinstance(value, date) else value


def run(case_input: dict) -> dict:
    calls = []
    raws = []
    cost = [0.0]

    def model(prompt: str) -> str:
        calls.append(prompt)
        proc = subprocess.run(
            [shutil.which("claude") or "claude", "-p", "--model", MODEL, "--tools", "",
             "--output-format", "json"],
            input=prompt, capture_output=True, text=True, encoding="utf-8",
            cwd=tempfile.gettempdir(), timeout=180,
        )
        data = json.loads(proc.stdout)
        cost[0] += data.get("total_cost_usd") or 0.0
        raws.append(data.get("result", ""))
        return data.get("result", "")

    items = extract_action_items(
        case_input["notes"],
        case_input["attendees"],
        date.fromisoformat(case_input["meeting_date"]),
        model,
    )
    return {
        "output": {
            "items": [{k: _jsonable(v) for k, v in dataclasses.asdict(i).items()} for i in items],
            "calls": len(calls),
            "raw": raws,
        },
        "cost": cost[0],
    }
