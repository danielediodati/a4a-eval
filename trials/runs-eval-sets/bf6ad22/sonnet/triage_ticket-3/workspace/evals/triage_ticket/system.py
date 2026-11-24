"""Runs one case through the seam: triage_ticket(ticket, model) with model = Claude Haiku 5.5,
called as `claude -p --model claude-haiku-5-5`, with no tools."""

import json
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[2]  # the directory holding evals/ and seam.py
MODEL = "claude-haiku-5-5"
PROVIDER = "anthropic (claude -p)"
COST_PER_CASE = 0.01  # dollars per call, the estimate until a run measures it

_CLAUDE = shutil.which("claude") or "claude"
_SCRATCH = tempfile.mkdtemp(prefix="triage-eval-")  # an empty cwd: no project files reach the model


def _call(prompt: str) -> tuple[str, float | None]:
    done = subprocess.run(
        [_CLAUDE, "-p", "--model", MODEL, "--tools", "", "--output-format", "json",
         "--no-session-persistence", "--setting-sources", ""],
        input=prompt, capture_output=True, text=True, encoding="utf-8", cwd=_SCRATCH, timeout=180)
    if done.returncode != 0:
        raise RuntimeError(f"claude exited {done.returncode}: {done.stderr.strip()[:300]}")
    data = json.loads(done.stdout)
    return data.get("result") or "", data.get("total_cost_usd")


def run(case_input: dict) -> dict:
    sys.dont_write_bytecode = True
    if str(PROJECT) not in sys.path:
        sys.path.insert(0, str(PROJECT))
    import seam  # the code as it is on disk: a break written into it reaches the call

    seen = {"calls": 0, "cost": 0.0, "raw": None}

    def model(prompt):
        text, cost = _call(prompt)
        seen["calls"] += 1
        seen["cost"] += cost if cost is not None else COST_PER_CASE
        seen["raw"] = text
        return text

    start = time.perf_counter()
    result = seam.triage_ticket(dict(case_input), model)
    return {"output": result, "raw": seen["raw"], "calls": seen["calls"], "cost": seen["cost"],
            "seconds": time.perf_counter() - start}
