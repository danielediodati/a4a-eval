"""Adapter: runs one case through triage_ticket, its model called with `claude -p`, no tools."""

import json
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from seam import triage_ticket  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.002  # dollars per call, a cautious estimate until a run measures it

# Replaces Claude Code's own system prompt, so the model receives what the seam sends and little else.
SYSTEM_PROMPT = "You are a helpful assistant."


def run(case_input):
    answers, costs, tokens = [], [], []

    def model(prompt):
        with tempfile.TemporaryDirectory() as empty:  # no project files or CLAUDE.md in reach
            done = subprocess.run(
                ["claude", "-p", "--model", MODEL, "--tools", "", "--system-prompt", SYSTEM_PROMPT,
                 "--setting-sources", "", "--strict-mcp-config", "--disable-slash-commands",
                 "--no-session-persistence", "--output-format", "json"],
                input=prompt, capture_output=True, text=True, encoding="utf-8", cwd=empty, timeout=180,
            )
        if done.returncode != 0:
            raise RuntimeError(f"claude exit {done.returncode}: {(done.stderr or done.stdout)[:500]}")
        reply = json.loads(done.stdout)
        if reply.get("is_error"):
            raise RuntimeError(f"claude error: {str(reply.get('result'))[:500]}")
        answers.append(reply["result"])
        costs.append(reply.get("total_cost_usd"))
        usage = reply.get("usage") or {}
        tokens.append(sum(usage.get(k) or 0 for k in (
            "input_tokens", "output_tokens", "cache_creation_input_tokens", "cache_read_input_tokens")))
        return reply["result"]

    result = triage_ticket(case_input, model)
    out = {"output": {**result, "model_answer_text": answers[-1]}, "calls": len(answers),
           "tokens": sum(tokens)}
    if costs and all(c is not None for c in costs):
        out["cost"] = sum(costs)
    return out
