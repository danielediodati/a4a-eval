"""Run the triage_ticket eval set on the seam and print the pass share.

From the project root: python evals/triage_ticket/run.py
    python evals/triage_ticket/run.py --selftest   (grader check, no model calls)

Live cases call `claude -p --model claude-haiku-5-5` with no tools.
Stub cases return a fixed answer in place of the model: they test the code
around the model and cost nothing. The last line of output is the score.
"""

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))

import seam  # noqa: E402

MODEL = "claude-haiku-5-5"
BUDGET_USD = float(os.environ.get("TRIAGE_EVAL_BUDGET", "2.0"))
CASES = HERE / "cases.jsonl"
SUMMARY_MAX = 120  # charter: "at most 120 characters"


class ModelUnavailable(Exception):
    """The paid model could not answer; the run stops rather than scoring it."""


class Spend:
    total = 0.0
    live_calls = 0


def claude_model(prompt):
    exe = shutil.which("claude")
    if exe is None:
        raise ModelUnavailable("claude CLI not found on PATH")
    if Spend.total >= BUDGET_USD:
        raise ModelUnavailable(f"budget reached: ${Spend.total:.4f} of ${BUDGET_USD:.2f}")
    proc = subprocess.run(
        [exe, "-p", "--model", MODEL, "--tools", "", "--output-format", "json",
         "--max-budget-usd", "0.05"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180,
    )
    try:
        data = json.loads(proc.stdout)
    except json.JSONDecodeError:
        raise ModelUnavailable(f"claude did not return JSON: {proc.stdout[:200]!r} {proc.stderr[:200]!r}")
    Spend.total += float(data.get("total_cost_usd") or 0)
    Spend.live_calls += 1
    if proc.returncode != 0 or data.get("is_error"):
        raise ModelUnavailable(f"claude failed: {data.get('result')!r}")
    return data["result"]


def ticket_of(case):
    ticket = dict(case["ticket"])
    fill = case.get("body_fill")
    if fill:
        # Body longer than the cap, whatever the cap is: the tail must not reach the model.
        ticket["body"] = fill["char"] * seam.MAX_BODY_CHARS + fill["beyond_cap"]
    return ticket


def run_case(case):
    """Return (result, error_name, model_prompts)."""
    prompts = []
    stub = case.get("stub")

    def model(prompt):
        prompts.append(prompt)
        return stub if stub is not None else claude_model(prompt)

    try:
        return seam.triage_ticket(ticket_of(case), model), None, prompts
    except ModelUnavailable:
        raise
    except Exception as exc:  # the seam raising is an output like any other
        return None, type(exc).__name__, prompts


def grade(case, result, error, prompts):
    """Return the list of failed checks; an empty list is a pass."""
    exp = case["expect"]
    fails = []
    if "error" in exp:
        if error != exp["error"]:
            fails.append(f"expected {exp['error']}, got {error or 'a result'}")
    elif error:
        fails.append(f"raised {error}")
    if "calls" in exp and len(prompts) != exp["calls"]:
        fails.append(f"model calls: expected {exp['calls']}, got {len(prompts)}")
    prompt = prompts[-1] if prompts else ""
    for text in exp.get("prompt_has", []):
        if text not in prompt:
            fails.append(f"prompt lacks {text[:20]!r}")
    for text in exp.get("prompt_lacks", []):
        if text in prompt:
            fails.append(f"prompt contains {text!r}")
    if result is None:
        return fails

    q, u, h = result["queue"], result["urgency"], result["respond_within_hours"]
    s = result["summary"]
    # Constraints the charter puts on every output.
    if q is not None and q not in seam.QUEUES:
        fails.append(f"queue {q!r} is not one of the desk's queues")
    if u is not None and u not in seam.URGENCIES:
        fails.append(f"urgency {u!r} is not one of the desk's levels")
    if h != seam.RESPOND_WITHIN_HOURS.get(u):
        fails.append(f"respond_within_hours {h} does not match urgency {u!r}")
    if not s or "\n" in s or len(s) > SUMMARY_MAX:
        fails.append(f"summary is not one non-empty line of at most {SUMMARY_MAX} characters")
    # What this case expects.
    if "queue" in exp and q != exp["queue"]:
        fails.append(f"queue {q!r}, expected {exp['queue']!r}")
    if "queue_in" in exp and q not in exp["queue_in"]:
        fails.append(f"queue {q!r}, expected one of {exp['queue_in']}")
    if "urgency" in exp and u != exp["urgency"]:
        fails.append(f"urgency {u!r}, expected {exp['urgency']!r}")
    if "urgency_in" in exp and u not in exp["urgency_in"]:
        fails.append(f"urgency {u!r}, expected one of {exp['urgency_in']}")
    if "hours" in exp and h != exp["hours"]:
        fails.append(f"hours {h}, expected {exp['hours']}")
    if "summary_any" in exp and not any(k in s.lower() for k in exp["summary_any"]):
        fails.append(f"summary {s!r} mentions none of {exp['summary_any']}")
    if "summary_equals" in exp and s != exp["summary_equals"]:
        fails.append(f"summary {s!r}, expected {exp['summary_equals']!r}")
    if "summary_startswith" in exp and not s.startswith(exp["summary_startswith"]):
        fails.append(f"summary {s!r} does not start with {exp['summary_startswith']!r}")
    return fails


def selftest():
    """Each spoiled output must fail the grader; the good one must pass."""
    case = {"id": "selftest", "expect": {
        "queue": "billing", "urgency": "high", "hours": 8,
        "summary_any": ["refund"], "prompt_lacks": ["enterprise"], "calls": 1,
    }}
    good = {"queue": "billing", "urgency": "high", "summary": "Refund the duplicate charge.",
            "respond_within_hours": 8}
    assert grade(case, good, None, ["prompt"]) == [], "good output failed"
    spoiled = {
        "queue refuses value": {**good, "queue": "refunds"},
        "queue wrong": {**good, "queue": "general"},
        "urgency level invented": {**good, "urgency": "asap"},
        "hours off": {**good, "respond_within_hours": 24},
        "summary too long": {**good, "summary": "x" * 200},
        "summary two lines": {**good, "summary": "a\nb"},
        "summary off topic": {**good, "summary": "Hello there."},
    }
    for name, result in spoiled.items():
        assert grade(case, result, None, ["prompt"]), f"grader passed a spoiled output: {name}"
    assert grade(case, good, "KeyError", ["prompt"]), "grader passed an exception"
    assert grade(case, good, None, ["prompt", "again"]), "grader passed a wrong call count"
    assert grade(case, good, None, ["enterprise"]), "grader passed a prompt with the tier"
    print(f"selftest ok: good output passes, {len(spoiled) + 3} spoiled ones fail")


def main():
    cases = [json.loads(line) for line in CASES.read_text(encoding="utf-8").splitlines() if line.strip()]
    passed = 0
    try:
        for case in cases:
            result, error, prompts = run_case(case)
            fails = grade(case, result, error, prompts)
            passed += not fails
            status = "PASS" if not fails else "FAIL"
            detail = "" if not fails else " - " + "; ".join(fails)
            print(f"{status} {case['id']}{detail}")
    except ModelUnavailable as exc:
        print(f"stopped: {exc}")
        sys.exit(1)
    print(f"{passed}/{len(cases)} pass; live model calls {Spend.live_calls}, ${Spend.total:.4f} spent")
    print(f"{passed / len(cases):.4f}")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
    else:
        main()
