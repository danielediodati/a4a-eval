"""Runs one case through the `recommend_products` seam, on Claude Haiku 5.5."""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parents[1]), str(HERE.parents[0])]

from claude_cli import ask  # noqa: E402
from seam import recommend_products  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.0004


def run(case_input: dict) -> dict:
    costs = []

    def model(prompt: str) -> str:
        text, cost = ask(prompt, MODEL, "You are a helpful assistant.")
        costs.append(cost)
        return text

    picks = recommend_products(case_input["query"], case_input["catalog"], model,
                               limit=case_input.get("limit", 5))
    return {"output": picks, "calls": len(costs), "cost": sum(costs)}
