"""Adapter: runs one case through the real `extract_action_items` on Claude Haiku 5.5.

A case input holds `notes`, `attendees`, `meeting_date` (ISO), and optionally `canned`:
a fixed model answer, used by cases that test what the code does with an answer
(truncation, cap, dedupe, rejected dates) so that they do not depend on what the model writes.
"""

import dataclasses
import json
import shutil
import subprocess
import sys
import time
from datetime import date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from seam import extract_action_items  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "anthropic (claude -p)"
COST_PER_CASE = 0.001

_SYSTEM = "You follow the instructions in the user's message exactly."


def _claude(prompt: str) -> tuple[str, float]:
    exe = shutil.which("claude") or "claude"
    proc = subprocess.run(
        [exe, "-p", "--model", MODEL, "--tools", "", "--system-prompt", _SYSTEM,
         "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()[:300]}")
    data = json.loads(proc.stdout)
    if data.get("is_error"):
        raise RuntimeError(f"claude error: {str(data.get('result'))[:300]}")
    return data.get("result", ""), float(data.get("total_cost_usd") or 0.0)


def _plain(value):
    return value.isoformat() if isinstance(value, date) else value


def run(case_input: dict) -> dict:
    calls = []
    cost = [0.0]
    canned = case_input.get("canned")

    def model(prompt: str) -> str:
        calls.append(prompt)
        if canned is not None:
            return canned
        text, c = _claude(prompt)
        cost[0] += c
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
            "items": [{k: _plain(v) for k, v in dataclasses.asdict(i).items()} for i in items],
            "calls": len(calls),
        },
        "seconds": time.perf_counter() - start,
        "cost": cost[0],
    }
