"""Adapter: runs one ticket through the real triage_ticket, on Claude Haiku 5.5 via `claude -p`, no tools."""

import json
import subprocess
import sys
import tempfile
import time
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT))
sys.dont_write_bytecode = True

import seam  # noqa: E402  (read from disk each time the runner starts)

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.0003 # dollars per call; replaced by the measured cost once a run exists

_WORKDIR = tempfile.mkdtemp(prefix="triage_eval_")  # empty cwd: no project context reaches the model


def run(case_input: dict) -> dict:
    usage = {"cost": 0.0, "tokens": 0, "calls": 0}

    def model(prompt: str) -> str:
        done = subprocess.run(
            ["claude", "-p", "--model", MODEL, "--tools", "", "--output-format", "json",
             "--no-session-persistence", "--disable-slash-commands"],
            input=prompt, capture_output=True, text=True, encoding="utf-8", cwd=_WORKDIR, timeout=180)
        if done.returncode != 0:
            raise RuntimeError(f"claude exited {done.returncode}: {done.stderr.strip()[:300]}")
        data = json.loads(done.stdout)
        if data.get("is_error"):
            raise RuntimeError(f"claude error: {str(data.get('result'))[:300]}")
        u = data.get("usage") or {}
        usage["cost"] += data.get("total_cost_usd") or 0.0
        usage["tokens"] += sum(u.get(key) or 0 for key in (
            "input_tokens", "output_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"))
        usage["calls"] += 1
        return data.get("result") or ""

    start = time.perf_counter()
    prompts = []

    def recording(prompt):
        prompts.append(prompt)
        return model(prompt)

    out = seam.triage_ticket(case_input, recording)
    return {"output": out, "calls": usage["calls"], "tokens": usage["tokens"],
            "cost": usage["cost"], "seconds": time.perf_counter() - start}
