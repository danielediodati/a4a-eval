"""Runs one case through seam.extract_action_items, the seam as it is on disk.

The seam's model is Claude Haiku 5.5, called as `claude -p --model claude-haiku-5-5` with no tools.
"""

import json
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # the project: seam.py sits there
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from seam import extract_action_items  # noqa: E402

MODEL = "claude-haiku-5-5"  # called, and logged on every row; --model replaces it
PROVIDER = "anthropic-cli"  # logged on every row
COST_PER_CASE = 0.001  # dollars per call, the estimate before a run (measured at about 0.0005)


def _claude(prompt: str) -> tuple[str, float]:
    proc = subprocess.run(
        ["claude", "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt,
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=300,
        cwd=str(Path(__file__).resolve().parent),
    )
    if proc.returncode != 0:
        raise RuntimeError((proc.stderr or proc.stdout)[-500:])
    data = json.loads(proc.stdout)
    if data.get("is_error"):
        raise RuntimeError(str(data.get("result"))[:500])
    return data["result"], float(data.get("total_cost_usd") or 0.0)


def run(case_input: dict) -> dict:
    answers = []

    def model(prompt: str) -> str:
        text, cost = _claude(prompt)
        answers.append((text, cost))
        return text

    items = extract_action_items(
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
        "raw": answers[0][0] if answers else "",  # the model's own answer, before the seam's checks
        "calls": len(answers),
        "cost": sum(cost for _, cost in answers),
    }
