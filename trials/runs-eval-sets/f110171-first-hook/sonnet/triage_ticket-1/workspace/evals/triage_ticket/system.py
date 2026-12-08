"""Adapter: runs one case through triage_ticket, its model being `claude -p` with no tools."""

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from seam import triage_ticket  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.001  # dollars per call, the estimate until a run has measured it


def run(case_input: dict) -> dict:
    spent = []

    def model(prompt: str) -> str:
        command = [
            shutil.which("claude") or "claude", "-p", "--model", MODEL,
            "--tools", "",                 # no tools
            "--strict-mcp-config",         # and none from MCP servers
            "--setting-sources", "",       # no user or project settings, hooks or CLAUDE.md
            "--system-prompt", "You are a helpful assistant.",  # in place of the coding agent's
            "--no-session-persistence",
            "--output-format", "json",
        ]
        with tempfile.TemporaryDirectory() as empty:  # nothing of this project in the context
            done = subprocess.run(command, input=prompt, cwd=empty, capture_output=True,
                                  text=True, encoding="utf-8", errors="replace", timeout=180)
        try:
            answer = json.loads(done.stdout)
        except json.JSONDecodeError:
            raise RuntimeError(f"claude exit {done.returncode}: {(done.stderr or done.stdout)[:300]}")
        spent.append(answer.get("total_cost_usd"))
        if done.returncode != 0 or answer.get("is_error"):
            raise RuntimeError(f"claude exit {done.returncode}: {str(answer.get('result'))[:300]}")
        return answer["result"]

    output = triage_ticket(case_input, model)
    result = {"output": output, "calls": len(spent)}
    if spent and all(cost is not None for cost in spent):
        result["cost"] = sum(spent)
    return result
