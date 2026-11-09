"""Runs one case through triage_ticket, on Claude Haiku 5.5 called with `claude -p`, no tools."""

import json
import subprocess
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # the project root, for seam.py

import seam  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.001  # dollars per call, measured: about $0.0002 to $0.001

_NEUTRAL_DIR = tempfile.gettempdir()  # no project files or CLAUDE.md around the call


def _build_ticket(case_input):
    ticket = {k: v for k, v in case_input.items() if k not in ("body_pad", "body_tail")}
    if "body_pad" in case_input or "body_tail" in case_input:
        pad = "word " * (case_input.get("body_pad", 0) // 5)
        ticket["body"] = ticket.get("body", "") + " " + pad + case_input.get("body_tail", "")
    return ticket


def run(case_input, model_answer=None):
    ticket = _build_ticket(case_input)
    prompts, cost = [], [0.0]
    answers = None
    if model_answer is not None:
        answers = list(model_answer) if isinstance(model_answer, list) else [model_answer]

    def model(prompt):
        prompts.append(prompt)
        if answers is not None:
            return answers.pop(0) if len(answers) > 1 else answers[0]
        done = subprocess.run(
            ["claude", "-p", "--model", MODEL, "--tools", "", "--output-format", "json",
             "--no-session-persistence"],
            input=prompt, capture_output=True, text=True, encoding="utf-8", cwd=_NEUTRAL_DIR, timeout=120)
        if done.returncode != 0:
            raise RuntimeError(done.stderr.strip() or f"claude exited {done.returncode}")
        data = json.loads(done.stdout)
        cost[0] += data.get("total_cost_usd") or 0.0
        return data.get("result", "")

    output, error = None, None
    try:
        output = seam.triage_ticket(ticket, model)
    except ValueError as exc:
        error = "ValueError"
    result = {"output": {"result": output, "error": error, "calls": len(prompts), "prompts": prompts}}
    result["calls"] = len(prompts)
    if answers is None:
        result["cost"] = cost[0]
    return result
