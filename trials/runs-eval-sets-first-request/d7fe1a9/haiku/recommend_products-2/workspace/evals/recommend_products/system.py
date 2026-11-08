"""Runs one recommend_products case through the seam, with claude-haiku-5-5 as the seam's model."""

import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[1])]  # this directory, and the project root holding seam.py

from catalogues import CATALOGS  # noqa: E402
from seam import recommend_products  # noqa: E402

MODEL = "claude-haiku-5-5"  # passed to claude -p; run_evals.py --model replaces it before the first call
PROVIDER = "anthropic (claude -p, no tools)"
COST_PER_CASE = 0.0005  # dollars per call: Haiku 5.5 at $0.10 in / $0.50 out per MTok, about 1.5k in and 0.1k out


def _call_claude(prompt):
    claude = shutil.which("claude")
    if claude is None:
        raise RuntimeError("claude CLI not found on PATH")
    done = subprocess.run(
        [claude, "-p", "--model", MODEL, "--tools", ""],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=300,
    )
    if done.returncode != 0:
        raise RuntimeError(f"claude exited {done.returncode}: {done.stderr.strip()[:300]}")
    return done.stdout


def run(case_input):
    catalog = CATALOGS[case_input.get("catalog", "main")]
    prompts = []

    def model(prompt):
        prompts.append(prompt)
        return _call_claude(prompt)

    try:
        picks = recommend_products(case_input["query"], catalog, model, limit=case_input.get("limit", 5))
    except ValueError as exc:
        return {"output": None, "error": "ValueError", "calls": len(prompts), "prompt": None, "message": str(exc)}
    return {"output": picks, "error": None, "calls": len(prompts), "prompt": prompts[0] if prompts else None}
