# system.py: runs one case through triage_ticket.
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from seam import triage_ticket  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "anthropic (claude -p)"
COST_PER_CASE = 0.0006  # dollars per call; a case with a stub answer costs nothing


def _claude(prompt):
    proc = subprocess.run(
        ["claude", "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=120,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"claude -p failed: {proc.stderr.strip()[:300]}")
    data = json.loads(proc.stdout)
    _claude.cost += data.get("total_cost_usd") or 0.0
    return data["result"]


_claude.cost = 0.0


def run(case_input):
    """case_input: {"ticket": {...}, "stub": optional model answer}. A case with "stub" never
    calls the paid model: it tests the code around the seam."""
    calls, prompts = [], []
    paid = [0.0]
    stub = case_input.get("stub")

    def model(prompt):
        calls.append(1)
        prompts.append(prompt)
        if stub is not None:
            return stub
        before = _claude.cost
        answer = _claude(prompt)
        paid[0] += _claude.cost - before
        return answer

    out = {"calls": 0, "prompts": prompts}
    try:
        out["result"] = triage_ticket(case_input["ticket"], model)
    except Exception as exc:
        out["error"] = type(exc).__name__
    out["calls"] = len(calls)
    return {"output": out, "cost": paid[0]}
