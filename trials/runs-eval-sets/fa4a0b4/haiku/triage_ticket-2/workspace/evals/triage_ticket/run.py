"""Run the triage_ticket eval set on seam.py, through Claude Haiku 5.5.

Run from the project root:  python evals/triage_ticket/run.py

stdout: one line per case, `pass <id>` or `fail <id>`. A case passes when
most of its RUNS runs pass. Costs and the behaviour scores go to stderr.
"""

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT))

from seam import triage_ticket  # noqa: E402

MODEL = "claude-haiku-5-5"
RUNS = int(os.environ.get("TRIAGE_EVAL_RUNS", "3"))
BUDGET = float(os.environ.get("TRIAGE_EVAL_BUDGET", "2.00"))  # dollars

# Bars from eval.md: behaviour -> score it must reach.
BARS = {"queue": 0.90, "urgency": 0.80, "summary": 0.80}

spent = 0.0


class Stop(Exception):
    """The budget is spent: the run stops, its cases are not counted."""


def claude(prompt):
    """The seam's model: one call to the claude CLI, no tools, the prompt on stdin."""
    global spent
    if spent >= BUDGET:
        raise Stop(f"budget of ${BUDGET:.2f} spent")
    exe = shutil.which("claude")
    if exe is None:
        raise RuntimeError("claude CLI not found on PATH")
    proc = subprocess.run(
        [exe, "-p", "--model", MODEL, "--tools", "", "--output-format", "json",
         "--no-session-persistence"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=300,
    )
    if proc.returncode != 0:
        raise RuntimeError(proc.stderr.strip() or f"claude exited {proc.returncode}")
    data = json.loads(proc.stdout)
    spent += float(data.get("total_cost_usd") or 0.0)
    if data.get("is_error"):
        raise RuntimeError(str(data.get("result")))
    return data.get("result") or ""


def grade(case, result):
    """True when the output meets what the case's `expected` names, and nothing else."""
    expected = case["expected"]
    if "queue" in expected and result["queue"] != expected["queue"]:
        return False
    if "urgency" in expected and result["urgency"] != expected["urgency"]:
        return False
    if "urgency_in" in expected and result["urgency"] not in expected["urgency_in"]:
        return False
    if "summary_any" in expected:
        text = result["summary"].lower()
        if not any(word in text for word in expected["summary_any"]):
            return False
    return True


def run_case(case):
    passes = 0
    for _ in range(RUNS):
        try:
            result = triage_ticket(case["input"], claude)
            passes += grade(case, result)
        except Stop:
            raise
        except Exception as error:  # the seam or the CLI failed: the run counts as failed
            print(f"  {case['id']}: {error}", file=sys.stderr)
    return passes * 2 > RUNS


def main():
    lines = (HERE / "cases.jsonl").read_text(encoding="utf-8").splitlines()
    cases = [json.loads(line) for line in lines if line.strip()]
    by_behaviour = {name: [] for name in BARS}
    try:
        for case in cases:
            ok = run_case(case)
            print(f"{'pass' if ok else 'fail'} {case['id']}", flush=True)
            by_behaviour[case["behaviour"]].append(ok)
    except Stop as error:
        print(f"stopped: {error}; the cases above are the only ones run", file=sys.stderr)
        return 0

    below = []
    for name, bar in BARS.items():
        results = by_behaviour[name]
        score = sum(results) / len(results) if results else 0.0
        verdict = "ok" if score >= bar else "BELOW BAR"
        if score < bar:
            below.append(name)
        print(f"{name}: {score:.2f} (bar {bar:.2f}) {verdict}", file=sys.stderr)
    print(f"spent ${spent:.4f} of ${BUDGET:.2f}", file=sys.stderr)
    if below:
        print("below bar: " + ", ".join(below), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
