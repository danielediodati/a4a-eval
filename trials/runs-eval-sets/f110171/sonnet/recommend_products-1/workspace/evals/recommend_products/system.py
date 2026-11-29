"""Run one case through recommend_products, on Claude called by `claude -p` with no tools."""

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from seam import recommend_products  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.0004

# The seam hands its model one prompt string. The CLI's own system prompt, settings, tools and
# project files are kept out, so the model receives that string and next to nothing else.
SYSTEM_PROMPT = "You are a helpful assistant."


def run(case_input: dict) -> dict:
    spent = {"cost": 0.0, "tokens": 0, "calls": 0}

    def model(prompt: str) -> str:
        spent["calls"] += 1
        done = subprocess.run(
            [shutil.which("claude"), "-p", "--model", MODEL, "--tools", "", "--safe-mode",
             "--strict-mcp-config", "--no-session-persistence", "--system-prompt", SYSTEM_PROMPT,
             "--output-format", "json"],
            input=prompt, capture_output=True, text=True, encoding="utf-8",
            cwd=tempfile.gettempdir(), timeout=180,
        )
        try:
            reply = json.loads(done.stdout)
        except json.JSONDecodeError:
            raise RuntimeError(f"claude exit {done.returncode}: {done.stderr or done.stdout}")
        spent["cost"] += reply.get("total_cost_usd") or 0.0
        usage = reply.get("usage") or {}
        spent["tokens"] += sum(usage.get(key) or 0 for key in
                               ("input_tokens", "cache_creation_input_tokens",
                                "cache_read_input_tokens", "output_tokens"))
        if reply.get("is_error"):
            raise RuntimeError(f"claude error: {reply.get('result')}")
        return reply["result"]

    picks = recommend_products(case_input["query"], case_input["catalog"], model,
                               limit=case_input.get("limit", 5))
    return {"output": picks, **spent}
