"""Runs one case through the seam: seam.triage_ticket, with Claude Haiku 5.5 through the claude CLI, no tools."""

import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

PROJECT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(PROJECT))
sys.dont_write_bytecode = True

import seam  # noqa: E402  (read from disk each time the runner starts)

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.0003 # dollars per call, an estimate until a run measures it


def run(case_input):
    paid = {"cost": 0.0, "tokens": 0, "calls": 0}

    def model(prompt):
        paid["calls"] += 1
        exe = shutil.which("claude") or "claude"
        done = subprocess.run(
            [exe, "-p", "--model", MODEL, "--tools", "", "--output-format", "json",
             "--no-session-persistence"],
            input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180,
        )
        if done.returncode != 0:
            raise RuntimeError(f"claude exit {done.returncode}: {done.stderr.strip()[:300]}")
        data = json.loads(done.stdout)
        paid["cost"] += float(data.get("total_cost_usd") or 0.0)
        usage = data.get("usage") or {}
        paid["tokens"] += int(usage.get("input_tokens") or 0) + int(usage.get("output_tokens") or 0)
        return data.get("result") or ""

    start = time.perf_counter()
    try:
        output = seam.triage_ticket(dict(case_input), model)
    except Exception as exc:
        exc.cost, exc.calls = paid["cost"] or COST_PER_CASE, max(paid["calls"], 1)
        raise
    return {"output": output, "calls": paid["calls"], "tokens": paid["tokens"] or None,
            "seconds": time.perf_counter() - start, "cost": paid["cost"] or COST_PER_CASE}
