"""Runs one recommend_products case through the seam, with the seam's own model: claude -p --model claude-haiku-5-5, no tools.

A case whose input holds `model_answer` gives the seam that answer instead of calling the model: those cases test
how the seam reads a model answer (markers, chatter, invented ids, long reasons), with no call and no cost.
"""

import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # the project: seam.py lives there
sys.path.insert(0, str(ROOT))
from seam import recommend_products  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.0005  # estimate only; each live call reports its real cost


def ask_claude(prompt):
    """One call of the seam's model. Returns (answer, dollars)."""
    exe = shutil.which("claude")
    if exe is None:
        raise RuntimeError("claude CLI not found on PATH")
    proc = subprocess.run(
        [exe, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=300,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr[-300:]}")
    data = json.loads(proc.stdout)
    if data.get("is_error"):
        raise RuntimeError(f"claude error: {data.get('result')}")
    return data["result"], float(data.get("total_cost_usd") or 0.0)


def run(case_input):
    prompts, answers, dollars = [], [], 0.0
    scripted = case_input.get("model_answer")

    def model(prompt):
        nonlocal dollars
        prompts.append(prompt)
        if scripted is not None:
            answers.append(scripted)
            return scripted
        answer, cost = ask_claude(prompt)
        dollars += cost
        answers.append(answer)
        return answer

    try:
        picks = recommend_products(case_input["query"], case_input["catalog"], model,
                                   limit=case_input.get("limit", 5))
    except ValueError as exc:
        return {"output": None, "error": type(exc).__name__, "calls": len(prompts),
                "prompt": prompts[0] if prompts else "", "answer": None, "cost": dollars}
    return {"output": picks, "error": None, "calls": len(prompts),
            "prompt": prompts[0] if prompts else "", "answer": answers[0] if answers else None,
            "cost": dollars}
