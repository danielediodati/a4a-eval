"""Runs one eval case through the real seam, with Claude Haiku 5.5 as its model."""

import json
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from seam import extract_action_items  # noqa: E402

MODEL = "claude-haiku-5-5"
DEFAULT_ATTENDEES = ["Ana Ruiz", "Tom Becker", "Priya Raman"]
DEFAULT_MEETING = "2026-03-03"


class ClaudeModel:
    """The seam's model: one `claude -p` call per prompt, no tools. Counts calls and spend."""

    def __init__(self):
        self.calls = 0
        self.cost_usd = 0.0
        self.exe = shutil.which("claude") or "claude"

    def __call__(self, prompt):
        self.calls += 1
        proc = subprocess.run(
            [self.exe, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
            input=prompt,
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=300,
        )
        if proc.returncode != 0:
            raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()}")
        data = json.loads(proc.stdout)
        self.cost_usd += float(data.get("total_cost_usd") or 0.0)
        return data["result"]


def run_case(case):
    """Return (items, calls, cost_usd, error) for one case."""
    model = ClaudeModel()
    attendees = case.get("attendees", DEFAULT_ATTENDEES)
    meeting = date.fromisoformat(case.get("meeting_date", DEFAULT_MEETING))
    try:
        items = extract_action_items(case["notes"], attendees, meeting, model)
        error = None
    except Exception as exc:  # a crash is a failed case, not a crashed run
        items, error = [], f"{type(exc).__name__}: {exc}"
    return items, model.calls, model.cost_usd, error
