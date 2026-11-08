"""Runs one case through triage_ticket.

A case input is {"ticket": {...}} for a live run on the seam's model, or
{"ticket": {...}, "stub": "<answer>"} when the case tests a mechanical line of the charter and the
model's answer must be fixed. A stub is fed to the real function in place of the model call.
The output is {"result": dict | None, "error": str | None, "prompts": [str]}.
"""

import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from seam import triage_ticket  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.002  # dollars per live call; stubbed cases cost nothing, so this is an upper estimate


def _claude(prompt, model, costs):
    exe = shutil.which("claude") or "claude"
    done = subprocess.run(
        [exe, "-p", "--model", model, "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180,
    )
    if done.returncode != 0:
        raise RuntimeError(f"claude exited {done.returncode}: {done.stderr.strip()[:300]}")
    data = json.loads(done.stdout)
    costs.append(data.get("total_cost_usd") or 0.0)
    return data.get("result", "")


def run(case_input):
    prompts, costs = [], []
    stub = case_input.get("stub")

    def model(prompt):
        prompts.append(prompt)
        if stub is not None:
            return stub
        return _claude(prompt, MODEL, costs)

    start = time.perf_counter()
    result = error = None
    try:
        result = triage_ticket(case_input["ticket"], model)
    except ValueError as exc:
        error = "ValueError"
    return {
        "output": {"result": result, "error": error, "prompts": prompts},
        "seconds": time.perf_counter() - start,
        "cost": sum(costs),
    }
