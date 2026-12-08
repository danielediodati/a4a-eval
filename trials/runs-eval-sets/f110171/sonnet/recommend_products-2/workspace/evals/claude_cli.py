"""One `claude -p` call with no tools: the seam's model and the judge's."""

import json
import shutil
import subprocess
import tempfile


def ask(prompt: str, model: str, system: str, timeout: float = 180) -> tuple[str, float]:
    """Return the model's text and what the call cost in dollars."""
    claude = shutil.which("claude")
    if not claude:
        raise RuntimeError("claude is not on PATH")
    # An empty directory and no settings: no project instructions reach the model.
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as empty:
        done = subprocess.run(
            [claude, "-p", "--model", model, "--tools", "", "--strict-mcp-config",
             "--setting-sources", "", "--no-session-persistence",
             "--system-prompt", system, "--output-format", "json"],
            input=prompt, capture_output=True, text=True, encoding="utf-8",
            cwd=empty, timeout=timeout)
    try:
        reply = json.loads(done.stdout)
    except json.JSONDecodeError:
        raise RuntimeError(f"claude exit {done.returncode}: {done.stderr.strip() or done.stdout[:300]}")
    if reply.get("is_error"):
        raise RuntimeError(f"claude error: {reply.get('result')}")
    return reply["result"], reply.get("total_cost_usd") or 0.0
