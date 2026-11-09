"""Runs one case through recommend_products, with Claude Haiku 5.5 as the seam's model.

A case input holds: query, catalog, limit (default 5), and optionally `stub_answer`: a canned
model answer, used in place of the real model by the cases that test the code around the model
(the charter's constrained lines). Every other case calls the real model.
"""

import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # the project root, for seam.py
from seam import recommend_products  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.02  # dollars per call, an estimate until a run measures it

CLAUDE = shutil.which("claude") or "claude"


def call_claude(prompt):
    """One call of `claude -p`, no tools. Returns (text, cost in dollars)."""
    import json
    with tempfile.TemporaryDirectory() as cwd:  # no project files or CLAUDE.md in reach
        proc = subprocess.run(
            [CLAUDE, "-p", "--model", MODEL, "--tools", "", "--output-format", "json",
             "--no-session-persistence"],
            input=prompt, capture_output=True, text=True, encoding="utf-8", cwd=cwd, timeout=240)
    if proc.returncode != 0:
        raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()[:300]}")
    data = json.loads(proc.stdout)
    if data.get("is_error"):
        raise RuntimeError(f"claude error: {str(data.get('result'))[:300]}")
    return data["result"], float(data.get("total_cost_usd") or 0.0)


def run(case_input):
    prompts, answers, cost = [], [], [0.0]

    def model(prompt):
        prompts.append(prompt)
        if "stub_answer" in case_input:
            answer = case_input["stub_answer"]
        else:
            answer, c = call_claude(prompt)
            cost[0] += c
        answers.append(answer)
        return answer

    start = time.perf_counter()
    error, picks = None, None
    try:
        picks = recommend_products(case_input["query"], case_input["catalog"], model,
                                   limit=case_input.get("limit", 5))
    except ValueError as exc:
        error = f"ValueError: {exc}"
    return {"output": {"picks": picks, "error": error, "prompts": prompts, "answers": answers},
            "cost": cost[0], "seconds": time.perf_counter() - start}
