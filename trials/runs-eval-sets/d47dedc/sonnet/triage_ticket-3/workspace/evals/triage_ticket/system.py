"""Runs one case through triage_ticket (seam.py), the model being `claude -p` on Haiku 5.5, no tools."""

import json
import shutil
import subprocess
import tempfile
from pathlib import Path

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.0003

SEAM = Path(__file__).resolve().parents[2] / "seam.py"
CLAUDE = shutil.which("claude") or "claude"


def load_seam():
    """seam.py read from disk on every call, so a break written into it reaches the run."""
    namespace = {"__name__": "seam_under_eval"}
    exec(compile(SEAM.read_text(encoding="utf-8"), str(SEAM), "exec"), namespace)
    return namespace


def run(case_input):
    seam = load_seam()
    spent = []

    def model(prompt):
        with tempfile.TemporaryDirectory() as cwd:  # no project files for the model to see
            done = subprocess.run(
                [CLAUDE, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
                input=prompt, capture_output=True, text=True, encoding="utf-8", cwd=cwd, timeout=180)
        if done.returncode != 0:
            raise RuntimeError(f"claude exit {done.returncode}: {done.stderr.strip()[:300]}")
        reply = json.loads(done.stdout)
        spent.append(reply.get("total_cost_usd") or 0.0)
        return reply.get("result") or ""

    output = seam["triage_ticket"](case_input, model)
    return {"output": output, "calls": len(spent), "cost": sum(spent)}
