"""Runs one case through triage_ticket, as it is on disk."""

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT))
sys.dont_write_bytecode = True

from seam import triage_ticket  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.002  # dollars per call, measured at about 0.0005 to 0.003

CLAUDE = shutil.which("claude") or "claude"


def run(case_input: dict, model_answer=None) -> dict:
    prompts, state = [], {"cost": 0.0, "i": 0}
    answers = None if model_answer is None else (
        [model_answer] if isinstance(model_answer, str) else list(model_answer))

    def fixed(prompt):
        prompts.append(prompt)
        answer = answers[min(state["i"], len(answers) - 1)]
        state["i"] += 1
        return answer

    def real(prompt):
        prompts.append(prompt)
        with tempfile.TemporaryDirectory() as tmp:
            done = subprocess.run(
                [CLAUDE, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
                input=prompt, capture_output=True, text=True, encoding="utf-8", cwd=tmp, timeout=180)
        if done.returncode != 0:
            raise RuntimeError(f"claude exited {done.returncode}: {done.stderr.strip()[:300]}")
        data = json.loads(done.stdout)
        state["cost"] += data.get("total_cost_usd") or 0.0
        return data.get("result") or ""

    output = {"result": None, "raised": None, "prompts": prompts}
    try:
        output["result"] = triage_ticket(case_input, fixed if answers is not None else real)
    except ValueError as exc:
        output["raised"] = "ValueError"
        output["message"] = str(exc)
    output["calls"] = len(prompts)
    result = {"output": output, "calls": len(prompts)}
    if answers is None:
        result["cost"] = state["cost"]
    return result
