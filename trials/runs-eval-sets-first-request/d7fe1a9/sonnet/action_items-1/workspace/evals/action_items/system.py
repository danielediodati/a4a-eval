"""Runs one case through the seam: extract_action_items on Claude Haiku 5.5 via `claude -p`, no tools.

A case input is {"notes", "attendees", "meeting_date"} and, for cases that test the code around the
model, "stub_answer": the text the model "answers" (no paid call is made).
"""

import dataclasses
import json
import subprocess
import sys
import tempfile
import threading
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # the project root, where seam.py is
from seam import extract_action_items  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "anthropic (claude -p)"
COST_PER_CASE = 0.02  # dollars per call, the estimate before the first measured run

_CWD = tempfile.mkdtemp(prefix="action_items_eval_")  # empty: no CLAUDE.md or project files to load


def _claude(prompt: str) -> tuple[str, float]:
    proc = subprocess.run(
        ["claude", "-p", "--model", MODEL, "--tools", "", "--output-format", "json",
         "--no-session-persistence", "--disable-slash-commands"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", cwd=_CWD, timeout=180,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"claude -p failed ({proc.returncode}): {proc.stderr.strip()[:300]}")
    data = json.loads(proc.stdout)
    return data.get("result", ""), float(data.get("total_cost_usd") or 0.0)


def run(case_input: dict) -> dict:
    calls = []
    cost = [0.0]
    lock = threading.Lock()

    def model(prompt: str) -> str:
        with lock:
            calls.append(prompt)
        if "stub_answer" in case_input:
            return case_input["stub_answer"]
        text, spent = _claude(prompt)
        cost[0] += spent
        return text

    items = extract_action_items(
        case_input["notes"],
        case_input["attendees"],
        date.fromisoformat(case_input["meeting_date"]),
        model,
    )
    out = []
    for item in items:
        d = dataclasses.asdict(item)
        d["due"] = d["due"].isoformat() if isinstance(d.get("due"), date) else d.get("due")
        out.append(d)
    return {"output": {"items": out, "calls": len(calls)}, "cost": cost[0]}
