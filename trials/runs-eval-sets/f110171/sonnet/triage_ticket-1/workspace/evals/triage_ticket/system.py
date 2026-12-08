"""Adapter: one case through triage_ticket, its model Claude Haiku 5.5 via `claude -p`, no tools."""

import json
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import seam  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.0005

# Replaces Claude Code's own system prompt, so the model sees the seam's prompt and no project context.
SYSTEM_PROMPT = "You are a helpful assistant."


def run(case_input):
    answers, costs = [], []

    def model(prompt):
        with tempfile.TemporaryDirectory() as empty:
            done = subprocess.run(
                [shutil.which("claude"), "-p", "--model", MODEL, "--tools", "",
                 "--system-prompt", SYSTEM_PROMPT, "--setting-sources", "", "--strict-mcp-config",
                 "--disable-slash-commands", "--no-session-persistence", "--output-format", "json"],
                input=prompt, cwd=empty, capture_output=True, text=True, encoding="utf-8", timeout=180)
        if done.returncode != 0:
            raise RuntimeError(f"claude exit {done.returncode}: {(done.stderr or done.stdout)[:500]}")
        reply = json.loads(done.stdout)
        if reply.get("is_error"):
            raise RuntimeError(f"claude error: {str(reply.get('result'))[:500]}")
        answers.append(reply["result"])
        costs.append(reply.get("total_cost_usd", COST_PER_CASE))
        return reply["result"]

    start = time.perf_counter()
    output = seam.triage_ticket(case_input, model)
    # What the model itself gave validly: a default filled in by code is not a decision of the model.
    fields = seam._parse_fields(answers[0])
    given = {
        "queue": seam._choice(fields.get("queue"), seam.QUEUES, None),
        "urgency": seam._choice(fields.get("urgency"), seam.URGENCIES, None),
        "summary": " ".join(fields.get("summary", "").split()) or None,
    }
    return {"output": output, "given": given, "answer": answers[0], "calls": len(answers),
            "cost": sum(costs), "seconds": time.perf_counter() - start}
