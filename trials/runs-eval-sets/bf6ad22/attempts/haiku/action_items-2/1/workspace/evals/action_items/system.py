"""Runs one case through seam.extract_action_items, the model being Claude Haiku 5.5 called with the
claude CLI and no tools. The raw model answer is kept beside the seam's output, so the grader can read
an owner the seam drops (an owner who was not in the meeting becomes None in the output)."""

import json
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # evals/action_items/system.py -> the project root, with seam.py

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.002  # dollars per call, the estimate used when the CLI reports no cost


def ask(prompt: str):
    """One call to the model: the prompt on stdin, no tools. Returns the answer and its cost, if reported."""
    exe = shutil.which("claude")
    if exe is None:
        raise RuntimeError("the claude CLI is not on PATH")
    done = subprocess.run(
        [exe, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300,
    )
    if done.returncode != 0:
        raise RuntimeError(done.stderr.strip() or f"claude exited with {done.returncode}")
    data = json.loads(done.stdout)
    if data.get("is_error"):
        raise RuntimeError(str(data.get("result")))
    return data["result"], data.get("total_cost_usd")


def run(case_input: dict) -> dict:
    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    import seam  # read from disk on each start of the runner, so a break written into the code reaches it

    answers, costs = [], []

    def model(prompt: str) -> str:
        text, cost = ask(prompt)
        answers.append(text)
        costs.append(cost)
        return text

    items = seam.extract_action_items(
        case_input["notes"],
        case_input["attendees"],
        date.fromisoformat(case_input["meeting_date"]),
        model,
    )
    cost = None if any(c is None for c in costs) else sum(costs)
    return {
        "output": [
            {"task": i.task, "owner": i.owner, "due": i.due.isoformat() if i.due else None} for i in items
        ],
        "raw": "\n".join(answers),
        "calls": len(answers),
        "cost": cost,
    }
