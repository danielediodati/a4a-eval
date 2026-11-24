"""Adapter: runs one case through seam.extract_action_items on Claude Haiku 5.5, called with
`claude -p`, no tools. The seam is imported from the project root each time the runner starts, so a
break written into seam.py reaches it."""

import json
import shutil
import subprocess
import sys
import tempfile
from datetime import date
from pathlib import Path

MODEL = "claude-haiku-5-5"
PROVIDER = "anthropic (claude -p)"
COST_PER_CASE = 0.0006  # dollars per call, measured at about $0.0002 to $0.001

PROJECT = Path(__file__).resolve().parents[2]  # the directory that holds evals/ and seam.py
sys.path.insert(0, str(PROJECT))
import seam  # noqa: E402

CLAUDE = shutil.which("claude") or "claude"


def run(case_input: dict) -> dict:
    spent = [0.0]

    def model(prompt: str) -> str:
        # An empty working directory, so no project file or CLAUDE.md reaches the model.
        with tempfile.TemporaryDirectory() as cwd:
            done = subprocess.run(
                [CLAUDE, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
                input=prompt, capture_output=True, text=True, encoding="utf-8",
                cwd=cwd, timeout=240,
            )
        if done.returncode != 0:
            raise RuntimeError(f"claude exited {done.returncode}: {done.stderr.strip()[:300]}")
        reply = json.loads(done.stdout)
        if reply.get("is_error"):
            raise RuntimeError(f"claude error: {str(reply.get('result'))[:300]}")
        spent[0] += reply.get("total_cost_usd") or 0.0
        return reply["result"]

    items = seam.extract_action_items(
        notes=case_input["notes"],
        attendees=case_input["attendees"],
        meeting_date=date.fromisoformat(case_input["meeting_date"]),
        model=model,
    )
    output = [
        {"task": i.task, "owner": i.owner, "due": i.due.isoformat() if i.due else None}
        for i in items
    ]
    return {"output": output, "calls": 1, "cost": spent[0]}
