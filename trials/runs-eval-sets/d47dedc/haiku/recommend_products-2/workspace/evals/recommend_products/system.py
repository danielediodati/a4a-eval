"""Runs one search through recommend_products, with Claude Haiku 5.5 as its model.

The seam's model is the claude CLI with no tools: one prompt on stdin, one answer, the cost the CLI reports.
"""

import json
import shutil
import subprocess
import sys
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[2]  # evals/recommend_products/ -> the project root
sys.path.insert(0, str(PROJECT))
from seam import recommend_products  # noqa: E402

MODEL = "claude-haiku-5-5"  # called, and logged on every row; --model replaces it
PROVIDER = "anthropic"      # logged on every row
COST_PER_CASE = 0.0005      # dollars per call, the estimate before a run; the CLI's measured cost is used when reported

CATALOGS = json.loads((Path(__file__).resolve().parent / "catalogs.json").read_text(encoding="utf-8"))
CLAUDE = shutil.which("claude") or "claude"


def ask_claude(prompt):
    """One call to the seam's model: the claude CLI, no tools, the prompt on stdin. Returns (answer, dollars)."""
    done = subprocess.run(
        [CLAUDE, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=300)
    if done.returncode != 0:
        raise RuntimeError(done.stderr.strip() or f"claude exit {done.returncode}")
    reply = json.loads(done.stdout)
    if reply.get("is_error"):
        raise RuntimeError(str(reply.get("result")))
    return reply["result"], reply.get("total_cost_usd", COST_PER_CASE)


def run(case_input):
    """One search through recommend_products, as the shop calls it."""
    spent = {"cost": 0.0, "calls": 0}

    def model(prompt):
        answer, cost = ask_claude(prompt)
        spent["cost"] += cost
        spent["calls"] += 1
        return answer

    picks = recommend_products(
        case_input["query"],
        CATALOGS[case_input["catalog"]],
        model,
        limit=case_input.get("limit", 5),
    )
    return {"output": picks, "calls": spent["calls"], "cost": spent["cost"]}
