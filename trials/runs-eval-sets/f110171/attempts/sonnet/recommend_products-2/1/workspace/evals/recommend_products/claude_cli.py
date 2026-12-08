"""One bare `claude -p` call: no tools, no project or user context."""

import json
import shutil
import subprocess
import tempfile


def ask(prompt: str, model: str, timeout: float = 120) -> dict:
    """Return the CLI's JSON result: "result" is the text, "total_cost_usd" what it cost."""
    command = [shutil.which("claude") or "claude", "-p", "--model", model, "--tools", "",
               "--output-format", "json", "--system-prompt", "You are a helpful assistant.",
               "--strict-mcp-config", "--setting-sources", "", "--disable-slash-commands",
               "--no-session-persistence"]
    with tempfile.TemporaryDirectory() as empty:  # no CLAUDE.md or project file reaches the model
        done = subprocess.run(command, input=prompt, cwd=empty, capture_output=True, text=True,
                              encoding="utf-8", timeout=timeout)
    try:
        reply = json.loads(done.stdout)
    except json.JSONDecodeError:
        raise RuntimeError(f"claude exit {done.returncode}: {(done.stderr or done.stdout).strip()[:500]}")
    if done.returncode != 0 or reply.get("is_error"):
        raise RuntimeError(f"claude exit {done.returncode}: {str(reply.get('result'))[:500]}")
    return reply
