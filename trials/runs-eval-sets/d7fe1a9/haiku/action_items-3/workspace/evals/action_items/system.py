"""Runs one case through the seam, `seam.extract_action_items`.

The seam's model is Claude Haiku 5.5, called as `claude -p --model claude-haiku-5-5` with no tools. A case
whose input carries `model_answer` gets that fixed answer instead: those cases test the code's constraints,
which must hold whatever the model writes, and cost nothing.
"""

import json
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # the project: seam.py sits here
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
import seam  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "anthropic, claude -p"
COST_PER_CASE = 0.002  # dollars per live call, a conservative estimate before a run; the CLI reports the real cost
SYSTEM_PROMPT = "You are a text-completion function. Reply with only the requested text."
MAX_CALL_USD = "0.05"  # a ceiling on any single call, as the CLI enforces it


def call_model(prompt):
    """One call to Haiku with no tools. Returns the answer text and what the call cost, in dollars."""
    proc = subprocess.run(
        ["claude", "-p", "--model", MODEL, "--tools", "", "--system-prompt", SYSTEM_PROMPT,
         "--no-session-persistence", "--max-budget-usd", MAX_CALL_USD, "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=300)
    data = json.loads(proc.stdout)
    if data.get("is_error"):
        raise RuntimeError(f"claude -p failed: {data.get('result') or data.get('subtype')}")
    return data["result"], float(data.get("total_cost_usd", 0.0))


def run(case_input):
    spent = []  # one entry per call the seam made: its cost, zero for a fixed answer
    last = {}

    def model(prompt):
        if "model_answer" in case_input:
            answer, cost = case_input["model_answer"], 0.0
        else:
            answer, cost = call_model(prompt)
        spent.append(cost)
        last["answer"] = answer
        return answer

    items = seam.extract_action_items(
        case_input["notes"],
        case_input["attendees"],
        date.fromisoformat(case_input["meeting_date"]),
        model,
    )
    output = [
        {
            "task": item.task,
            "owner": item.owner,
            "due": item.due.isoformat() if item.due else None,
            # The seam keeps no rejected date yet (charter: "A due date code rejected must not look like one
            # never given"); an attribute it may come to have is read here, and absent it reads None.
            "rejected_due": getattr(item, "rejected_due", None),
        }
        for item in items
    ]
    return {"output": output, "calls": len(spent), "cost": sum(spent), "raw": last.get("answer")}
