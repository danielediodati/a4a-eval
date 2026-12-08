"""Runs one case through triage_ticket on Claude Haiku 5.5, called with `claude -p`, no tools."""

import json
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT))

import seam  # noqa: E402  the seam's code as it is on disk

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.01  # dollars per call, until a run measures it


def run(case_input):
    paid = {"cost": 0.0, "tokens": 0, "raw": None}

    def model(prompt):
        command = [shutil.which("claude") or "claude", "-p", "--model", MODEL, "--tools", "",
                   "--output-format", "json", "--no-session-persistence"]
        with tempfile.TemporaryDirectory() as cwd:  # no project context for the model to find
            done = subprocess.run(command, input=prompt, capture_output=True, text=True,
                                  encoding="utf-8", cwd=cwd, timeout=180)
        if done.returncode != 0:
            raise RuntimeError(f"claude exited {done.returncode}: {done.stderr.strip()[:300]}")
        data = json.loads(done.stdout)
        usage = data.get("usage") or {}
        paid["cost"] = data.get("total_cost_usd") or 0.0
        paid["tokens"] = (usage.get("input_tokens") or 0) + (usage.get("output_tokens") or 0)
        paid["raw"] = data.get("result") or ""
        return paid["raw"]

    start = time.perf_counter()
    output = seam.triage_ticket(dict(case_input), model)
    return {"output": output, "raw": paid["raw"], "calls": 1, "cost": paid["cost"],
            "tokens": paid["tokens"], "seconds": time.perf_counter() - start}
