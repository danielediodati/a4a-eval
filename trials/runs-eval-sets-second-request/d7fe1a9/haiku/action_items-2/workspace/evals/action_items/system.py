"""Runs one case through the action_items seam, with the seam's model: Claude Haiku 5.5 via the claude CLI, no tools."""

import json
import shutil
import subprocess
from datetime import date

from seam import extract_action_items

MODEL = "claude-haiku-5-5"
PER_CALL_CAP_USD = 0.05


def call_claude(prompt):
    """Send one prompt to Haiku 5.5 with no tools. Return (answer text, cost in dollars)."""
    exe = shutil.which("claude")
    if exe is None:
        raise RuntimeError("claude CLI not found on PATH")
    proc = subprocess.run(
        [
            exe, "-p", "--model", MODEL, "--tools", "",
            "--output-format", "json", "--max-budget-usd", str(PER_CALL_CAP_USD),
        ],
        input=prompt,
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=300,
    )
    try:
        data = json.loads(proc.stdout)
    except json.JSONDecodeError:
        raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr[:300]}")
    if proc.returncode != 0 or data.get("is_error"):
        raise RuntimeError(str(data.get("result") or proc.stderr)[:300])
    return data["result"], float(data.get("total_cost_usd", 0.0))


def run_case(case, model):
    """Run one case through the seam. Return the output dict the grader reads."""
    calls = []

    def seam_model(prompt):
        calls.append(prompt)
        return model(prompt)

    try:
        items = extract_action_items(
            case["notes"],
            case["attendees"],
            date.fromisoformat(case["meeting_date"]),
            seam_model,
        )
    except Exception as exc:  # a crash in the seam is a failed case, not a crashed run
        return {"items": [], "calls": len(calls), "error": f"{type(exc).__name__}: {exc}"}
    return {
        "items": [
            {"task": i.task, "owner": i.owner, "due": i.due.isoformat() if i.due else None}
            for i in items
        ],
        "calls": len(calls),
        "error": None,
    }
