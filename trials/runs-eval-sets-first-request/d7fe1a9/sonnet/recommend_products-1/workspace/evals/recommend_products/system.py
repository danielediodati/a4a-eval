"""Runs one case through the real seam.recommend_products, on Claude Haiku 5.5 via the claude CLI, no tools.

A case input is {"query", "catalog", "limit"?} and, for a canned case, "fake_answer": the model's answer is
then this string and no paid call is made (it exercises the code around the model).
"""

import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from seam import recommend_products  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.002


def _ask(prompt, state):
    exe = shutil.which("claude") or "claude"
    proc = subprocess.run(
        [exe, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"claude failed: {proc.stderr.strip()[:300]}")
    data = json.loads(proc.stdout)
    state["cost"] += data.get("total_cost_usd") or 0.0
    return data["result"]


def run(case_input):
    state = {"prompts": [], "answers": [], "cost": 0.0}
    fake = case_input.get("fake_answer")

    def model(prompt):
        state["prompts"].append(prompt)
        answer = fake if fake is not None else _ask(prompt, state)
        state["answers"].append(answer)
        return answer

    start = time.perf_counter()
    out = {"picks": None, "error": None}
    try:
        out["picks"] = recommend_products(
            case_input["query"], case_input["catalog"], model, limit=case_input.get("limit", 5))
    except Exception as exc:  # the seam raising is an outcome some cases expect
        out["error"] = type(exc).__name__
    out["calls"] = len(state["prompts"])
    out["prompts"] = state["prompts"]
    out["answers"] = state["answers"]
    return {"output": out, "cost": state["cost"], "seconds": time.perf_counter() - start}
