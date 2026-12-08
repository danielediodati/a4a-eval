"""Runs one case through the real seam, `extract_action_items`, on Claude Haiku 5.5 via `claude -p`."""

import json
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # the project root, where seam.py is
sys.dont_write_bytecode = True
import seam  # noqa: E402  (read from disk each time the runner starts: a break written into it is seen)

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.0004

_CLAUDE = shutil.which("claude") or "claude"
_local = threading.local()


def _model(prompt: str) -> str:
    """The seam's model: `claude -p`, no tools, one call. Its cost is kept for the case."""
    with tempfile.TemporaryDirectory() as cwd:  # no project files or CLAUDE.md around it
        done = subprocess.run(
            [_CLAUDE, "-p", "--model", MODEL, "--tools", "", "--disable-slash-commands",
             "--no-session-persistence", "--setting-sources", "", "--output-format", "json"],
            input=prompt, capture_output=True, text=True, encoding="utf-8", cwd=cwd, timeout=300)
    if done.returncode != 0:
        raise RuntimeError(f"claude exited {done.returncode}: {done.stderr.strip()[:300]}")
    data = json.loads(done.stdout)
    _local.cost = getattr(_local, "cost", 0.0) + (data.get("total_cost_usd") or 0.0)
    if data.get("is_error"):
        raise RuntimeError(f"claude error: {str(data.get('result'))[:300]}")
    return data.get("result") or ""


def run(case_input: dict) -> dict:
    _local.cost = 0.0
    start = time.perf_counter()
    items = seam.extract_action_items(
        case_input["notes"], case_input["attendees"], date.fromisoformat(case_input["meeting_date"]), _model)
    output = [{"task": i.task, "owner": i.owner, "due": i.due.isoformat() if i.due else None} for i in items]
    return {"output": output, "calls": 1, "cost": _local.cost, "seconds": time.perf_counter() - start}
