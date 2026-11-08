"""Adapter: runs one case through triage_ticket in seam.py, with the model called as `claude -p`.

A case whose input has "model_answer" gets that text in place of the model's answer: the case then
tests the code's reading of an answer, and no model is called for it.
"""

import json
import subprocess
import sys
from pathlib import Path

MODEL = "claude-haiku-5-5"
PROVIDER = "claude -p, no tools"
COST_PER_CASE = 0.0002  # dollars per call, measured on a probe call; each call reports its own cost

ROOT = Path(__file__).resolve().parents[2]  # the project: seam.py sits there
sys.path.insert(0, str(ROOT))
from seam import triage_ticket  # noqa: E402


def _ask_model(prompt: str) -> tuple[str, float]:
    proc = subprocess.run(
        ["claude", "-p", "--model", MODEL, "--tools", "", "--output-format", "json",
         "--no-session-persistence"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180,
    )
    data = json.loads(proc.stdout) if proc.stdout.strip() else {}
    if proc.returncode != 0 or data.get("is_error"):
        raise RuntimeError(f"claude exit {proc.returncode}: {proc.stderr.strip()[:300] or data.get('result')}")
    return data["result"], float(data.get("total_cost_usd") or 0.0)


def run(case_input: dict) -> dict:
    state = {"calls": 0, "cost": 0.0, "prompt": ""}

    def model(prompt: str) -> str:
        state["calls"] += 1
        state["prompt"] = prompt
        if case_input.get("model_answer") is not None:
            return case_input["model_answer"]
        answer, cost = _ask_model(prompt)
        state["cost"] += cost
        return answer

    try:
        output = triage_ticket(case_input["ticket"], model)
    except ValueError:
        if state["calls"]:  # a ValueError after a call is a crash, not the refusal the seam makes
            raise
        output = {"error": "ValueError"}
    return {"output": output, "calls": state["calls"], "prompt": state["prompt"], "cost": state["cost"]}
