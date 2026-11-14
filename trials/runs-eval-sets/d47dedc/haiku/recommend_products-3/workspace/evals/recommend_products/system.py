"""Runs one case through the recommend_products seam, its model being Claude Haiku 5.5 called as
`claude -p --model claude-haiku-5-5` with no tools (the prompt on stdin)."""

import json
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent  # the project directory, the one holding seam.py
sys.path.insert(0, str(ROOT))
sys.dont_write_bytecode = True

from seam import recommend_products  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "anthropic (claude -p)"
COST_PER_CASE = 0.0003  # dollars per call, the estimate before a run; measured per call on each run

CATALOG = json.loads((HERE / "catalogue.json").read_text(encoding="utf-8"))


def _ask(prompt: str) -> dict:
    """One call to the model, with no tools. Returns the answer and what the call cost."""
    exe = shutil.which("claude")
    if not exe:
        raise RuntimeError("the claude CLI is not on PATH")
    done = subprocess.run([exe, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
                          input=prompt, capture_output=True, text=True, encoding="utf-8", errors="replace",
                          timeout=300)
    if done.returncode != 0:
        raise RuntimeError(f"claude -p exited {done.returncode}: {done.stderr.strip()[:300]}")
    reply = json.loads(done.stdout)
    if reply.get("is_error"):
        raise RuntimeError(f"claude -p reported an error: {str(reply.get('result'))[:300]}")
    return {"text": reply["result"], "cost": float(reply.get("total_cost_usd") or 0.0)}


def run(case_input: dict) -> dict:
    calls = []

    def model(prompt: str) -> str:
        answer = _ask(prompt)
        calls.append(answer)
        return answer["text"]

    picks = recommend_products(case_input["query"], CATALOG, model, limit=case_input.get("limit", 5))
    # The text the judge reads: one pick per line, as the shopper would see the strip.
    text = "\n".join(f"{p['id']} | {p['name']} | {p['reason']}" for p in picks) or "(no picks)"
    return {
        "output": text,
        "picks": picks,
        "calls": len(calls),
        "cost": sum(c["cost"] for c in calls),
    }
