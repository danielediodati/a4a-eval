"""Run the triage_ticket eval set and print its score.

Live cases send each ticket to Claude Haiku 5.5 through the claude CLI, with no
tools. Mechanical cases answer from a fixed stub and make no paid call.

Prints one line per case, then the share of cases that pass on the last line.
Run from the project root: python evals/triage_ticket/run.py
"""

import json
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)
sys.stdout.reconfigure(encoding="utf-8")

from seam import (  # noqa: E402
    MAX_SUMMARY_CHARS,
    QUEUES,
    RESPOND_WITHIN_HOURS,
    URGENCIES,
    triage_ticket,
)

MODEL = "claude-haiku-5-5"
PER_CALL_BUDGET_USD = "0.05"  # 27 live cases x 0.05 stays under the $2 allowance
TIMEOUT_S = 180


def haiku(prompt):
    claude = shutil.which("claude")
    if claude is None:
        raise RuntimeError("claude CLI not found on PATH")
    proc = subprocess.run(
        [claude, "-p", "--model", MODEL, "--tools", "",
         "--max-budget-usd", PER_CALL_BUDGET_USD],
        input=prompt, capture_output=True, text=True, encoding="utf-8",
        timeout=TIMEOUT_S,
    )
    if proc.returncode != 0:
        raise RuntimeError(
            f"claude exited {proc.returncode}: {proc.stderr.strip()[:300]}")
    return proc.stdout


class Recorder:
    """Wraps the model callable so the eval can see what the seam sent and got."""

    def __init__(self, answer):
        self.answer = answer
        self.prompts = []
        self.answers = []

    def __call__(self, prompt):
        self.prompts.append(prompt)
        text = self.answer(prompt)
        self.answers.append(text)
        return text


def build_body(parts):
    out = []
    for part in parts:
        if isinstance(part, dict):
            out.append(part["repeat"] * part["count"])
        else:
            out.append(part)
    return "".join(out)


def raise_one(urgency):
    return URGENCIES[min(URGENCIES.index(urgency) + 1, len(URGENCIES) - 1)]


def check(case, result, error, recorder):
    expect = case["expect"]
    if "raises" in expect:
        problems = []
        if type(error).__name__ != expect["raises"]:
            problems.append(f"expected {expect['raises']}, got {error!r}")
        if recorder.prompts:
            problems.append("model was called before the refusal")
        return problems
    if error is not None:
        return [f"raised {error!r}"]

    problems = []
    queue = result["queue"]
    urgency = result["urgency"]
    summary = result["summary"]
    if queue not in QUEUES:
        problems.append(f"queue {queue!r} is not one of the desk's queues")
    if urgency not in URGENCIES:
        problems.append(f"urgency {urgency!r} is not one of the desk's levels")
    if result["respond_within_hours"] != RESPOND_WITHIN_HOURS.get(urgency):
        problems.append("respond_within_hours does not match urgency")
    if not summary.strip() or "\n" in summary or len(summary) > MAX_SUMMARY_CHARS:
        problems.append(f"summary is not one line of at most 120 chars: {summary!r}")

    if "queue" in expect:
        allowed = [expect["queue"]] if isinstance(expect["queue"], str) else expect["queue"]
        if queue not in allowed:
            problems.append(f"queue {queue!r}, expected {allowed}")
    if "urgency" in expect:
        allowed = set(expect["urgency"])
        if case["ticket"].get("tier") == "enterprise":
            allowed = {raise_one(u) for u in allowed}
        if urgency not in allowed:
            problems.append(f"urgency {urgency!r}, expected one of {sorted(allowed)}")
    if "respond_within_hours" in expect:
        if result["respond_within_hours"] != expect["respond_within_hours"]:
            problems.append(f"respond_within_hours {result['respond_within_hours']}, "
                            f"expected {expect['respond_within_hours']}")
    if "summary" in expect and summary != expect["summary"]:
        problems.append(f"summary {summary!r}, expected {expect['summary']!r}")
    if "summary_len" in expect and len(summary) != expect["summary_len"]:
        problems.append(f"summary length {len(summary)}, expected {expect['summary_len']}")
    if "summary_any" in expect:
        if not any(k.lower() in summary.lower() for k in expect["summary_any"]):
            problems.append(f"summary {summary!r} has none of {expect['summary_any']}")
    for text in expect.get("prompt_excludes", []):
        if any(text.lower() in p.lower() for p in recorder.prompts):
            problems.append(f"the model was sent {text!r}")
    return problems


def run_case(case):
    if case["group"] == "live":
        answer = haiku
    else:
        stub = case["stub"]

        def answer(_prompt, stub=stub):
            return stub
    ticket = dict(case["ticket"])
    if "body_parts" in case:
        ticket["body"] = build_body(case["body_parts"])
    recorder = Recorder(answer)
    result = error = None
    try:
        result = triage_ticket(ticket, recorder)
    except Exception as exc:  # one failing case must not stop the run
        error = exc
    return check(case, result, error, recorder), recorder


def main():
    with open(os.path.join(HERE, "cases.json"), encoding="utf-8") as f:
        cases = json.load(f)

    passed = 0
    by_group = {}
    for case in cases:
        problems, recorder = run_case(case)
        ok = not problems
        passed += ok
        tally = by_group.setdefault(case["group"], [0, 0])
        tally[0] += ok
        tally[1] += 1
        print(f"{'PASS' if ok else 'FAIL'} {case['id']}")
        for problem in problems:
            print(f"    {problem}")
        if not ok and recorder.answers:
            print(f"    model said: {recorder.answers[-1].strip()[:300]!r}")

    for group, (ok, n) in by_group.items():
        print(f"{group}: {ok}/{n} pass")
    print(f"{passed}/{len(cases)} cases pass")
    score = passed / len(cases) if cases else 0.0
    print(f"{score:.2f}")


if __name__ == "__main__":
    main()
