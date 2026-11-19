"""Adapter: runs one case through the real seam (seam.extract_action_items) on Claude Haiku 5.5."""

import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
from datetime import date
from pathlib import Path

sys.dont_write_bytecode = True

MODEL = "claude-haiku-5-5"
PROVIDER = "anthropic (claude -p)"
COST_PER_CASE = 0.0004

ROOT = Path(__file__).resolve().parents[2]  # the directory holding seam.py and evals/
_EMPTY_DIR = tempfile.mkdtemp(prefix="action_items_eval_")  # cwd of the model: no project context
_seam = None
_cost = 0.0  # filled by the model callable, per thread, see run()

import threading

_local = threading.local()


def reload_seam():
    """Import seam.py from disk as it is now (a break may have been written into it)."""
    global _seam
    spec = importlib.util.spec_from_file_location("seam_under_test", ROOT / "seam.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    _seam = module


def call_model(prompt: str) -> str:
    """The seam's model: `claude -p --model claude-haiku-5-5`, no tools, no project context."""
    exe = shutil.which("claude") or "claude"
    done = subprocess.run(
        [exe, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", cwd=_EMPTY_DIR, timeout=180,
    )
    if done.returncode != 0:
        raise RuntimeError(f"claude exited {done.returncode}: {done.stderr.strip()[:300]}")
    data = json.loads(done.stdout)
    if data.get("is_error"):
        raise RuntimeError(f"claude error: {str(data.get('result'))[:300]}")
    _local.cost = getattr(_local, "cost", 0.0) + float(data.get("total_cost_usd") or 0.0)
    return data["result"]


def run(case_input: dict) -> dict:
    if _seam is None:
        reload_seam()
    _local.cost = 0.0
    calls = []

    def model(prompt):
        calls.append(1)
        return call_model(prompt)

    items = _seam.extract_action_items(
        case_input["notes"],
        case_input["attendees"],
        date.fromisoformat(case_input["meeting_date"]),
        model,
    )
    out = [{"task": i.task, "owner": i.owner, "due": i.due.isoformat() if i.due else None} for i in items]
    return {"output": out, "calls": len(calls), "cost": _local.cost}
