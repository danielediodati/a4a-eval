"""Adapter: runs one case through triage_ticket in ../../seam.py, as it is on disk."""
import importlib.util
import json
import shutil
import subprocess
from pathlib import Path

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.001

SEAM = Path(__file__).resolve().parents[2] / "seam.py"


def _load():
    spec = importlib.util.spec_from_file_location("seam_under_eval", SEAM)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _ask(prompt):
    """One call to the seam's model: claude -p, no tools. Returns (text, cost)."""
    done = subprocess.run(
        [shutil.which("claude") or "claude", "-p", "--model", MODEL, "--tools", "",
         "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180)
    if done.returncode != 0:
        raise RuntimeError(f"claude exited {done.returncode}: {done.stderr.strip()[:300]}")
    data = json.loads(done.stdout)
    if data.get("is_error"):
        raise RuntimeError(f"claude error: {str(data.get('result'))[:300]}")
    return data.get("result") or "", float(data.get("total_cost_usd") or 0.0)


def run(case_input, model_answer=None):
    seam = _load()
    state = {"calls": 0, "prompts": [], "cost": 0.0}

    def model(prompt):
        state["calls"] += 1
        state["prompts"].append(prompt)
        if model_answer is not None:
            return model_answer
        text, cost = _ask(prompt)
        state["cost"] += cost
        return text

    out = {"result": None, "error": None}
    try:
        out["result"] = seam.triage_ticket(dict(case_input["ticket"]), model)
    except ValueError as exc:
        out["error"] = "ValueError"
    out["calls"] = state["calls"]
    out["prompt"] = state["prompts"][0] if state["prompts"] else ""
    return {"output": out, "calls": state["calls"], "cost": state["cost"]}
