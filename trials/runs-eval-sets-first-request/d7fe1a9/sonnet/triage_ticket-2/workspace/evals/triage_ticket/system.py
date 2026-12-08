"""Runs one case through `triage_ticket` in seam.py.

A case input is {"ticket": {...}, "scripted": null | "<model answer>"}.
- scripted null: the model is the real one, `claude -p --model claude-haiku-5-5` with no tools.
- scripted text: the model is a stub that answers that text, for the charter lines that are
  code (parsing, nulls, tier, hours, caps); it costs nothing. The stub is the model's slot in the
  seam, so the whole function is still what runs.

The output records what the seam did: its result or the exception it raised, and every prompt it
sent to the model, so the grader can check the tier never left the code and the body was cut.
"""

import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from seam import triage_ticket  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.001  # dollars per call, an estimate until a run measures it (one call measured: $0.0002)
TIMEOUT = 180

_CLAUDE = shutil.which("claude") or "claude"


def _claude(prompt, meter):
    """One call to the real model: no tools, in an empty directory so no project context loads."""
    with tempfile.TemporaryDirectory() as cwd:
        proc = subprocess.run(
            [_CLAUDE, "-p", "--model", MODEL, "--tools", "", "--output-format", "json",
             "--no-session-persistence"],
            input=prompt, capture_output=True, text=True, encoding="utf-8",
            cwd=cwd, timeout=TIMEOUT,
        )
    if proc.returncode != 0:
        raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()[:300]}")
    data = json.loads(proc.stdout)
    meter["cost"] += data.get("total_cost_usd") or 0.0
    usage = data.get("usage") or {}
    meter["tokens"] += (usage.get("input_tokens") or 0) + (usage.get("output_tokens") or 0) \
        + (usage.get("cache_creation_input_tokens") or 0) + (usage.get("cache_read_input_tokens") or 0)
    return data.get("result") or ""


def _expand(ticket):
    """`{PAD:n}` in a body stands for n filler characters, so a case can hold a very long body."""
    body = re.sub(r"\{PAD:(\d+)\}", lambda m: "x" * int(m.group(1)), ticket.get("body", ""))
    return {**ticket, "body": body}


def run(case_input):
    ticket = _expand(case_input["ticket"])
    scripted = case_input.get("scripted")
    prompts, answers = [], []
    meter = {"cost": 0.0, "tokens": 0}

    def model(prompt):
        prompts.append(prompt)
        answer = scripted if scripted is not None else _claude(prompt, meter)
        answers.append(answer)
        return answer

    result, error = None, None
    try:
        result = triage_ticket(ticket, model)
    except ValueError as exc:
        error = "ValueError"
    output = {"result": result, "error": error, "prompts": prompts, "answers": answers}
    return {"output": output, "cost": meter["cost"], "tokens": meter["tokens"] or None}
