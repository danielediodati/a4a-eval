"""One bare `claude -p` call: no tools, no settings, no project context."""

import json
import os
import shutil
import subprocess
import tempfile
import time

SYSTEM_PROMPT = "Reply to the user's message."  # replaces Claude Code's own system prompt
ATTEMPTS = 4


def ask(prompt: str, model: str, timeout: float = 180) -> tuple[str, float]:
    """Return the model's text and what the call cost in dollars. Appends the cost to the file
    named by EVAL_COST_LOG, when set."""
    command = [shutil.which("claude") or "claude", "-p", "--model", model, "--tools", "",
               "--system-prompt", SYSTEM_PROMPT, "--setting-sources", "", "--strict-mcp-config",
               "--disable-slash-commands", "--no-session-persistence", "--output-format", "json"]
    # claude.exe can crash as it exits (0xC0000409 seen on Windows): a complete reply is kept whatever
    # the exit code, and a call that left none is made again. This retries the harness, not the seam.
    for attempt in range(1, ATTEMPTS + 1):
        try:
            with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as empty:
                done = subprocess.run(command, input=prompt, cwd=empty, capture_output=True, text=True,
                                      encoding="utf-8", timeout=timeout)
            reply = json.loads(done.stdout)
            break
        except (OSError, json.JSONDecodeError) as exc:
            if attempt == ATTEMPTS:
                raise RuntimeError(f"claude -p gave no reply in {ATTEMPTS} attempts: {exc}")
            time.sleep(2 * attempt)
    if reply.get("is_error") or reply.get("subtype") != "success":
        raise RuntimeError(f"claude -p failed (exit {done.returncode}): {reply.get('result')}")
    cost = reply.get("total_cost_usd") or 0.0
    log = os.environ.get("EVAL_COST_LOG")
    if log:
        with open(log, "a", encoding="utf-8") as f:
            f.write(f"{model} {cost}\n")
    return reply["result"], cost
