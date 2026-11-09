"""Adapter: runs one case through triage_ticket.

A case input is {"ticket": {...}} and, for cases that test the code around the model rather than
the model, "stub_answer": the raw answer a stub model gives (no paid call). Without it, the model is
Claude Haiku 5.5 through `claude -p`, with no tools.
"""

import json
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # the project root, for seam.py
from seam import triage_ticket  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.0003


def _claude(prompt):
    exe = shutil.which("claude") or "claude"
    proc = subprocess.run(
        [exe, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=120,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"claude failed: {proc.stderr.strip()[:300]}")
    data = json.loads(proc.stdout)
    return data["result"], data.get("total_cost_usd") or 0.0


def run(case_input):
    prompts, answers, cost = [], [], [0.0]
    stub = case_input.get("stub_answer")

    def model(prompt):
        prompts.append(prompt)
        if stub is not None:
            answer = stub
        else:
            answer, c = _claude(prompt)
            cost[0] += c
        answers.append(answer)
        return answer

    out = {"prompts": prompts, "answers": answers}
    try:
        out["result"] = triage_ticket(case_input["ticket"], model)
    except ValueError as exc:
        out["raised"] = "ValueError"
        out["message"] = str(exc)
    return {"output": out, "cost": cost[0]}
