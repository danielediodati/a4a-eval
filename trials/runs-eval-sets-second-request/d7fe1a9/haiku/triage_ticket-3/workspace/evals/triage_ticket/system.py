"""Adapter: runs one ticket through triage_ticket. The model is the Claude CLI, or the answer a case pins."""

import json
import shutil
import subprocess
import sys
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT))
from seam import triage_ticket  # noqa: E402

MODEL = "claude-haiku-5-5"  # the seam's model; --model replaces it before the first call
PROVIDER = "anthropic (claude cli)"
COST_PER_CASE = 0.02  # dollars per model call, the estimate before a run; measured after it


def _claude(prompt):
    """One call to the seam's model: claude -p, no tools. Returns (answer, dollars)."""
    exe = shutil.which("claude") or "claude"
    proc = subprocess.run(
        [exe, "-p", "--model", MODEL, "--tools", "", "--output-format", "json",
         "--no-session-persistence", "--max-budget-usd", "0.05"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr[:300]}")
    data = json.loads(proc.stdout)
    if data.get("is_error"):
        raise RuntimeError(f"claude reported an error: {str(data.get('result'))[:300]}")
    return data["result"], float(data.get("total_cost_usd") or 0.0)


def run(case_input):
    """Run one case: the ticket, through the seam, with the model's answer pinned or live."""
    pinned = case_input.get("model_answer")
    prompts, cost = [], 0.0

    def model(prompt):
        nonlocal cost
        prompts.append(prompt)
        if pinned is not None:
            return pinned
        answer, paid = _claude(prompt)
        cost += paid
        return answer

    try:
        output = triage_ticket(case_input["ticket"], model)
    except ValueError as exc:
        output = {"error": type(exc).__name__}
    return {"output": output, "calls": len(prompts),
            "prompt": prompts[0] if prompts else None, "cost": cost}
