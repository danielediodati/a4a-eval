"""Runs one recommend_products case through seam.py. The seam's model is claude-haiku-5-5, called
through the claude CLI with no tools. A case names its catalogue in catalogs.json."""

import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]  # the project: seam.py sits beside evals/
sys.path.insert(0, str(ROOT))
from seam import recommend_products  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "anthropic, via claude -p"
COST_PER_CASE = 0.001  # dollars per call, the estimate before a run (measured: about 0.0002 a call)
MAX_CALL_USD = "0.05"  # a ceiling the CLI enforces on each call

CATALOGS = json.loads((HERE / "catalogs.json").read_text(encoding="utf-8"))


def _ask(prompt, spent):
    """One call to the model. Its cost is added to `spent`, also when it fails."""
    done = subprocess.run(
        ["claude", "-p", "--model", MODEL, "--tools", "", "--output-format", "json",
         "--no-session-persistence", "--max-budget-usd", MAX_CALL_USD],
        input=prompt, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
    try:
        reply = json.loads(done.stdout)
    except json.JSONDecodeError:
        error = RuntimeError(f"claude exited {done.returncode}: {done.stderr.strip()[:300]}")
        error.cost = sum(spent)
        raise error
    spent.append(float(reply.get("total_cost_usd") or 0.0))
    if done.returncode or reply.get("is_error"):
        error = RuntimeError(f"claude: {reply.get('result') or done.stderr.strip()[:300]}")
        error.cost = sum(spent)
        raise error
    return reply["result"]


def run(case_input: dict) -> dict:
    spent, answers = [], []

    def model(prompt):
        answer = _ask(prompt, spent)
        answers.append(answer)
        return answer

    picks = recommend_products(case_input["query"], CATALOGS[case_input["catalog"]], model,
                               limit=case_input.get("limit", 5))
    return {"output": {"picks": picks, "answer": answers[-1] if answers else None},
            "calls": len(spent), "cost": sum(spent)}
