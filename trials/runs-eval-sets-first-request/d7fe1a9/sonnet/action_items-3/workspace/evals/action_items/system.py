"""Runs one case through the action_items seam (seam.py at the project root).

A case input has `notes`, `attendees`, `meeting_date` (ISO) and, optionally, `model_answer`:
with it the model is a canned answer (no paid call), without it the model is Claude Haiku 5.5
through `claude -p`, no tools.
"""

import dataclasses
import json
import shutil
import subprocess
import sys
import tempfile
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from seam import extract_action_items  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.02


def _claude(prompt: str, usage: dict) -> str:
    exe = shutil.which("claude") or "claude"
    with tempfile.TemporaryDirectory() as cwd:  # no project context picked up
        proc = subprocess.run(
            [exe, "-p", "--model", MODEL, "--tools", "", "--output-format", "json",
             "--no-session-persistence", "--disable-slash-commands"],
            input=prompt, capture_output=True, text=True, encoding="utf-8", cwd=cwd, timeout=180,
        )
    if proc.returncode != 0:
        raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()[:300]}")
    data = json.loads(proc.stdout)
    usage["cost"] += float(data.get("total_cost_usd") or 0.0)
    if data.get("is_error"):
        raise RuntimeError(f"claude error: {str(data.get('result'))[:300]}")
    return data["result"]


def _jsonable(value):
    if value is None:
        return None
    if isinstance(value, date):
        return value.isoformat()
    return value if isinstance(value, (str, int, float, bool)) else repr(value)


def run(case_input: dict) -> dict:
    prompts, usage = [], {"cost": 0.0}
    canned = "model_answer" in case_input

    def model(prompt: str) -> str:
        prompts.append(prompt)
        return case_input["model_answer"] if canned else _claude(prompt, usage)

    items = extract_action_items(
        case_input["notes"], case_input["attendees"], date.fromisoformat(case_input["meeting_date"]), model
    )
    out = []
    for item in items:
        fields = {f.name: getattr(item, f.name) for f in dataclasses.fields(item)}
        extra = {k: _jsonable(v) for k, v in fields.items() if k not in ("task", "owner", "due")}
        out.append({"task": fields["task"], "owner": _jsonable(fields["owner"]),
                    "due": _jsonable(fields["due"]), "extra": extra})
    return {"output": {"items": out, "calls": len(prompts)}, "cost": usage["cost"]}
