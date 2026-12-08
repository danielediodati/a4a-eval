"""The action_items seam, run through its entry point: seam.extract_action_items, with the model
claude-haiku-5-5 called as `claude -p --model claude-haiku-5-5` with no tools."""

import json
import subprocess
from datetime import date

import seam  # the project's seam.py, read from disk; the runner reloads it before each run

MODEL = "claude-haiku-5-5"
PROVIDER = "claude CLI (claude -p)"
# Dollars per call, the estimate before a run. A measured call costs well under a cent.
COST_PER_CALL = 0.002


def _ask(prompt: str, spent: dict) -> str:
    """One call of the seam's model: the prompt on stdin, no tools, the answer's text back."""
    proc = subprocess.run(
        ["claude", "-p", "--model", MODEL, "--tools", "", "--output-format", "json",
         "--no-session-persistence"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=300,
    )
    data = json.loads(proc.stdout) if proc.stdout.strip() else {}
    spent["cost"] += float(data.get("total_cost_usd") or 0.0)
    if proc.returncode != 0 or data.get("is_error"):
        detail = str(data.get("result") or proc.stderr).strip()[:200]
        raise RuntimeError(f"claude exited {proc.returncode}: {detail}")
    return data["result"]


def run(case_input: dict) -> dict:
    spent = {"cost": 0.0}
    answers = []

    def model(prompt: str) -> str:
        answer = _ask(prompt, spent)
        answers.append(answer)
        return answer

    items = seam.extract_action_items(
        case_input["notes"],
        case_input["attendees"],
        date.fromisoformat(case_input["meeting_date"]),
        model,
    )
    return {
        "output": [{"task": i.task, "owner": i.owner, "due": i.due.isoformat() if i.due else None}
                   for i in items],
        "raw": answers[0] if answers else "",
        "calls": len(answers),
        "cost": spent["cost"],
    }
