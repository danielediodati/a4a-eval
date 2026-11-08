"""Runs one case through `triage_ticket` (seam.py).

A case input is {"ticket": {...}} for a live case, the model being Claude Haiku 5.5 called as
`claude -p --model claude-haiku-5-5` with no tools. A case that also has "scripted" (a string)
tests the seam's code, the constrained lines of the charter: the model is replaced by a fake that
answers that string, so the case costs nothing and is the same on every run.
"""

import json
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import seam  # noqa: E402  (the seam under test, at the project root)

MODEL = "claude-haiku-5-5"
PROVIDER = "anthropic (claude -p, no tools)"
COST_PER_CASE = 0.0006  # dollars per call, the estimate; the real cost is read from the CLI


class Recorder:
    """The `model` the seam is given: records every prompt, answers live or from a script."""

    def __init__(self, scripted=None):
        self.scripted = scripted
        self.prompts = []
        self.cost = 0.0
        self.tokens = 0

    def __call__(self, prompt):
        self.prompts.append(prompt)
        if self.scripted is not None:
            return self.scripted
        exe = shutil.which("claude") or "claude"
        done = subprocess.run(
            [exe, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
            input=prompt, capture_output=True, text=True, encoding="utf-8",
            cwd=tempfile.gettempdir(), timeout=180,
        )
        if done.returncode != 0:
            raise RuntimeError(f"claude exited {done.returncode}: {done.stderr.strip()[:300]}")
        data = json.loads(done.stdout)
        if data.get("is_error"):
            raise RuntimeError(f"claude error: {str(data.get('result'))[:300]}")
        self.cost += data.get("total_cost_usd") or 0.0
        usage = data.get("usage") or {}
        self.tokens += (usage.get("input_tokens") or 0) + (usage.get("output_tokens") or 0)
        return data["result"]


def run(case_input):
    model = Recorder(case_input.get("scripted"))
    start = time.perf_counter()
    result, error = None, None
    try:
        result = seam.triage_ticket(case_input["ticket"], model)
    except ValueError as exc:
        error = "ValueError"
    out = {
        "output": {"result": result, "error": error, "calls": len(model.prompts),
                   "prompts": model.prompts},
        "seconds": time.perf_counter() - start,
        "cost": model.cost,
    }
    if model.tokens:
        out["tokens"] = model.tokens
    return out
