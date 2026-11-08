"""Adapter: runs one recommend_products case through the seam, on Claude Haiku 5.5 via the claude CLI, no tools."""

import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # the project: seam.py sits beside evals/
sys.path.insert(0, str(ROOT))
from seam import recommend_products  # noqa: E402

MODEL = "claude-haiku-5-5"  # read at each call, so run_evals.py --model takes effect
PROVIDER = "anthropic-cli"
COST_PER_CASE = 0.0003  # dollars per call: the estimate before a run; a short call measured about $0.00016


def _claude(prompt: str) -> tuple[str, float]:
    """One call to `claude -p` on MODEL with no tools: the answer text and what the call cost."""
    exe = shutil.which("claude")
    if exe is None:
        raise RuntimeError("the claude CLI is not on PATH")
    proc = subprocess.run(
        [exe, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=300,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr[:300]}")
    data = json.loads(proc.stdout)
    if data.get("is_error"):
        raise RuntimeError(str(data.get("result"))[:300])
    return data["result"], float(data.get("total_cost_usd") or 0.0)


def run(case_input: dict) -> dict:
    prompts, costs = [], []

    def model(prompt: str) -> str:
        prompts.append(prompt)
        text, cost = _claude(prompt)
        costs.append(cost)
        return text

    try:
        picks = recommend_products(case_input["query"], case_input["catalog"], model, limit=case_input["limit"])
    except ValueError as exc:
        if case_input["limit"] >= 1:
            raise
        # The seam refuses a limit below 1 before any call: that refusal is the answer.
        return {"output": {"raised": type(exc).__name__}, "calls": len(prompts), "prompts": prompts, "cost": 0.0}
    return {"output": picks, "calls": len(prompts), "prompts": prompts, "cost": sum(costs)}
