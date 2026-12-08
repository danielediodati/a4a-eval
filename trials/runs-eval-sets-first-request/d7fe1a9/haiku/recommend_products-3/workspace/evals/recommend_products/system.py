"""Runs one case through recommend_products. The seam's model is Claude Haiku 5.5, called with
`claude -p --model claude-haiku-5-5` and no tools: one call per prompt, the answer as the model wrote it."""

import json
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))  # the project root, where seam.py lives
from seam import recommend_products  # noqa: E402

MODEL = "claude-haiku-5-5"  # the runner sets it from --model before the first call; read at call time
PROVIDER = "claude-cli"
COST_PER_CASE = 0.0002  # measured: about $0.0001 per call on a short prompt; the runner re-measures

CATALOGS = json.loads((HERE / "catalog.json").read_text(encoding="utf-8"))
CLAUDE = shutil.which("claude") or "claude"


def _call(prompt: str, model: str) -> tuple[str, float]:
    """One call to the model through the Claude CLI: no tools, no session kept. Returns (answer, dollars)."""
    proc = subprocess.run(
        [CLAUDE, "-p", "--model", model, "--tools", "", "--output-format", "json",
         "--no-session-persistence", "--disable-slash-commands", "--max-budget-usd", "0.05"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=300,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()[:300]}")
    try:
        data = json.loads(proc.stdout)
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"claude printed no JSON: {exc}") from None
    if data.get("is_error"):
        raise RuntimeError(f"claude error: {str(data.get('result'))[:300]}")
    return data["result"], float(data.get("total_cost_usd") or 0.0)


def run(case_input: dict) -> dict:
    catalog = CATALOGS[case_input["catalog"]]
    limit = case_input.get("limit", 5)
    counter = {"calls": 0, "cost": 0.0}

    def model(prompt: str) -> str:
        counter["calls"] += 1
        answer, cost = _call(prompt, MODEL)
        counter["cost"] += cost
        return answer

    try:
        picks = recommend_products(case_input["query"], catalog, model, limit=limit)
    except ValueError as exc:  # the seam's own refusal: limit below 1. Any other error is a crash.
        return {"output": {"error": "ValueError", "message": str(exc)}, "calls": counter["calls"],
                "cost": counter["cost"]}
    return {"output": picks, "calls": counter["calls"], "cost": counter["cost"]}
