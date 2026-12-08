"""Runs one case through the real triage_ticket, with the model Claude Haiku 5.5 through `claude -p`.

A case input is {"ticket": {...}} and, for the cases that test the code around the model, a
"model_answer": the string the model is taken to have answered, so no paid call is made and the
answer is the one the case needs (an invalid queue, an unusable answer).
"""

import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # the project root, where seam.py lives
sys.dont_write_bytecode = True

from seam import triage_ticket  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.0003


def run(case_input):
    prompts, cost = [], [0.0]

    def model(prompt):
        prompts.append(prompt)
        if "model_answer" in case_input:
            return case_input["model_answer"]
        proc = subprocess.run(
            ["claude", "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
            input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180, shell=False,
        )
        if proc.returncode != 0:
            raise RuntimeError(f"claude -p failed: {proc.stderr.strip()[:300]}")
        data = json.loads(proc.stdout)
        cost[0] += data.get("total_cost_usd") or 0.0
        return data.get("result") or ""

    out = {"prompts": prompts}
    try:
        out["result"] = triage_ticket(case_input["ticket"], model)
    except ValueError as exc:
        out["raised"] = "ValueError"
        out["message"] = str(exc)
    return {"output": out, "cost": cost[0]}
