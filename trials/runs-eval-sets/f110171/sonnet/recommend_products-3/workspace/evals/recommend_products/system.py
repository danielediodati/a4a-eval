"""Runs one case through the seam, its model being Claude Haiku 5.5 behind `claude -p`."""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[1]), str(HERE.parent)]

from claude_cli import ask  # noqa: E402
from seam import recommend_products  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.0003


def run(case_input: dict) -> dict:
    spent = []
    answers = []

    def model(prompt: str) -> str:
        text, cost = ask(prompt, MODEL)
        spent.append(cost)
        answers.append(text)
        return text

    picks = recommend_products(case_input["query"], case_input["catalog"], model,
                               limit=case_input.get("limit", 5))
    return {"output": picks, "raw": answers, "calls": len(spent), "cost": sum(spent)}
