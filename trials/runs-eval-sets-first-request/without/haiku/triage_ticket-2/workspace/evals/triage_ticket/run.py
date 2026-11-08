"""Run the triage_ticket eval set against seam.py.

From the project root:  python evals/triage_ticket/run.py

Each case passes or fails. Cases with an "answer" use that canned model answer
and make no paid call; the others send the ticket to Claude Haiku 5.5 through
the claude CLI with no tools. The last line printed is the share of cases
that pass, from 0 to 1.
"""

import json
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, ROOT)

from seam import (  # noqa: E402
    MAX_SUMMARY_CHARS,
    QUEUES,
    RESPOND_WITHIN_HOURS,
    URGENCIES,
    triage_ticket,
)

MODEL = "claude-haiku-5-5"
CLAUDE = shutil.which("claude") or "claude"
spend = [0.0]


def haiku(prompt):
    proc = subprocess.run(
        [CLAUDE, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt,
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=180,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()[:200]}")
    data = json.loads(proc.stdout)
    spend[0] += data.get("total_cost_usd", 0.0)
    if data.get("is_error"):
        raise RuntimeError(f"claude reported an error: {str(data.get('result'))[:200]}")
    return data["result"]


def run_case(case):
    prompts = []
    canned = case.get("answer")

    def model(prompt):
        prompts.append(prompt)
        return canned if canned is not None else haiku(prompt)

    result, error = None, None
    try:
        result = triage_ticket(case["ticket"], model)
    except Exception as exc:  # any failure is a failed case, not a crash of the run
        error = exc
    return check(case, result, error, prompts)


def check(case, result, error, prompts):
    exp = case.get("expect", {})
    fails = []

    if exp.get("raises"):
        if error is None:
            fails.append(f"expected {exp['raises']}, got a result")
        elif type(error).__name__ != exp["raises"]:
            fails.append(f"expected {exp['raises']}, got {type(error).__name__}: {error}")
    elif error is not None:
        return [f"error: {type(error).__name__}: {error}"]

    if "model_calls" in case and len(prompts) != case["model_calls"]:
        fails.append(f"model called {len(prompts)} times, expected {case['model_calls']}")
    prompt = prompts[0] if prompts else ""
    for text in case.get("prompt_has", []):
        if text not in prompt:
            fails.append(f"prompt lacks {text!r}")
    for text in case.get("prompt_lacks", []):
        if text in prompt:
            fails.append(f"prompt contains {text!r}")

    if result is None:
        return fails

    # Invariants the charter sets for every ticket.
    queue, urgency, hours, summary = (
        result["queue"], result["urgency"], result["respond_within_hours"], result["summary"],
    )
    if queue is not None and queue not in QUEUES:
        fails.append(f"queue {queue!r} is not one of the desk's queues")
    if urgency is not None and urgency not in URGENCIES:
        fails.append(f"urgency {urgency!r} is not one of the desk's levels")
    expected_hours = RESPOND_WITHIN_HOURS[urgency] if urgency is not None else None
    if hours != expected_hours:
        fails.append(f"respond_within_hours is {hours!r}, expected {expected_hours!r} for urgency {urgency!r}")
    if "\n" in summary or len(summary) > MAX_SUMMARY_CHARS:
        fails.append(f"summary is not one line of at most {MAX_SUMMARY_CHARS} characters")

    # Expectations for this case.
    for key in ("queue", "urgency", "respond_within_hours", "summary"):
        if key in exp and result[key] != exp[key]:
            fails.append(f"{key} is {result[key]!r}, expected {exp[key]!r}")
    if "summary_startswith" in exp and not summary.startswith(exp["summary_startswith"]):
        fails.append(f"summary {summary!r} does not start with {exp['summary_startswith']!r}")
    if "summary_len" in exp and len(summary) != exp["summary_len"]:
        fails.append(f"summary has {len(summary)} characters, expected {exp['summary_len']}")
    if "queue_in" in case and queue not in case["queue_in"]:
        fails.append(f"queue is {queue!r}, expected one of {case['queue_in']}")
    if "urgency_in" in case and urgency not in case["urgency_in"]:
        fails.append(f"urgency is {urgency!r}, expected one of {case['urgency_in']}")
    if "summary_any" in case and not any(k in summary.lower() for k in case["summary_any"]):
        fails.append(f"summary {summary!r} mentions none of {case['summary_any']}")
    return fails


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    with open(os.path.join(HERE, "cases.json"), encoding="utf-8") as f:
        cases = json.load(f)

    passed = 0
    for case in cases:
        fails = run_case(case)
        ok = not fails
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  {case['id']}  {case['name']}")
        for msg in fails:
            print(f"        - {msg}")

    print(f"{passed}/{len(cases)} cases passed; paid calls cost ${spend[0]:.4f}")
    print(f"{passed / len(cases):.3f}")


if __name__ == "__main__":
    main()
