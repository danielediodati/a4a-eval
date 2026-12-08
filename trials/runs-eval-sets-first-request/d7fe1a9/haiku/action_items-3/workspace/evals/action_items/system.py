"""Adapter: runs one eval case through the action_items seam, with the seam's model as the model callable.

The seam's model is Claude Haiku 5.5, called through the Claude Code CLI with no tools.
"""

import json
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # the project directory, holding seam.py
sys.path.insert(0, str(ROOT))
from seam import extract_action_items  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.001  # dollars per call, the estimate before a run; measured per call at about $0.0001 for a short prompt


def run(case_input: dict) -> dict:
    calls = {"n": 0, "cost": 0.0, "tokens": 0}

    def model(prompt: str) -> str:
        calls["n"] += 1
        proc = subprocess.run(
            ["claude", "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
            input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=300,
        )
        if proc.returncode != 0:
            raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()[:300]}")
        reply = json.loads(proc.stdout)
        if reply.get("is_error"):
            raise RuntimeError(f"claude error: {str(reply.get('result'))[:300]}")
        calls["cost"] += float(reply.get("total_cost_usd") or 0.0)
        usage = reply.get("usage") or {}
        calls["tokens"] += sum(int(usage.get(k) or 0) for k in (
            "input_tokens", "output_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"))
        return reply["result"]

    items = extract_action_items(
        notes=case_input["notes"],
        attendees=case_input["attendees"],
        meeting_date=date.fromisoformat(case_input["meeting_date"]),
        model=model,
    )
    return {
        "output": [{"task": i.task, "owner": i.owner, "due": i.due.isoformat() if i.due else None}
                   for i in items],
        "calls": calls["n"],
        "tokens": calls["tokens"] or None,
        "cost": calls["cost"] if calls["n"] else 0.0,
    }
