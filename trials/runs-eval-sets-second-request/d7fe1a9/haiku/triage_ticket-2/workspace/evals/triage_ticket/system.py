"""Runs one triage_ticket case through the seam. The seam's model is Claude Haiku 5.5, called through
the claude CLI with no tools: `claude -p --model claude-haiku-5-5`. Standard library only."""

import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # the project: seam.py sits here
sys.path.insert(0, str(ROOT))
from seam import MAX_BODY_CHARS, triage_ticket  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.0003  # estimate before a run: measured at about $0.0002 per call; the runner uses measured cost once a run exists


def _call(prompt: str) -> tuple[str, float]:
    """One model call through the claude CLI. Returns the answer and what the call cost."""
    claude = shutil.which("claude") or "claude"
    proc = subprocess.run(
        [claude, "-p", "--model", MODEL, "--tools", "", "--output-format", "json", "--no-session-persistence"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=300,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()[:300]}")
    reply = json.loads(proc.stdout)
    if reply.get("is_error"):
        raise RuntimeError(f"claude reported an error: {str(reply.get('result'))[:300]}")
    return reply["result"], float(reply.get("total_cost_usd") or 0.0)


def run(case_input: dict) -> dict:
    """Run triage_ticket on the case's ticket, the model being the CLI call above. Returns the output
    together with what the model was sent and answered, so the grader can check the seam's steps."""
    prompts, answers, cost = [], [], 0.0

    def model(prompt: str) -> str:
        nonlocal cost
        answer, spent = _call(prompt)
        prompts.append(prompt)
        answers.append(answer)
        cost += spent
        return answer

    try:
        output = triage_ticket(case_input["ticket"], model)
    except ValueError as exc:  # the seam refuses a ticket with neither subject nor body
        output = {"error": type(exc).__name__}
    return {
        "output": output,
        "raw": answers,
        "prompts": prompts,
        "calls": len(answers),
        "cap": MAX_BODY_CHARS,
        "cost": cost,
    }
