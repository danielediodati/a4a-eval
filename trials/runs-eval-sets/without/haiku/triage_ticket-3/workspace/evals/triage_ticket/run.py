"""Run the triage_ticket eval set on the seam. Prints `pass <id>` or `fail <id>` per case.

Run from the project root:  python evals/triage_ticket/run.py [-v]
Details of failures go to stderr with -v; stdout is only the pass/fail lines.
Exit status is 1 if any case fails.
"""

import argparse
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))

from seam import triage_ticket  # noqa: E402
from cases import CASES  # noqa: E402

# From evals/triage_ticket/charter.md
QUEUES = ("billing", "technical", "account", "shipping", "general")
URGENCIES = ("low", "normal", "high", "urgent")
RESPOND_WITHIN_HOURS = {"low": 72, "normal": 24, "high": 8, "urgent": 1}
SUMMARY_MAX = 120

HAIKU_COMMAND = ["claude", "-p", "--model", "claude-haiku-5-5", "--tools", "", "--no-session-persistence"]


def haiku(prompt):
    proc = subprocess.run(
        HAIKU_COMMAND,
        input=prompt,
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=180,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()[:300]}")
    return proc.stdout


class Model:
    """Callable handed to the seam. Records every prompt; answers with a fixed reply or asks Haiku."""

    def __init__(self, answer=None):
        self.answer = answer
        self.prompts = []

    def __call__(self, prompt):
        self.prompts.append(prompt)
        return haiku(prompt) if self.answer is None else self.answer


def matches(value, expected):
    """expected: None means null; a list means any of its values; otherwise exact."""
    if expected is None:
        return value is None
    if isinstance(expected, list):
        return value in expected
    return value == expected


def check(case):
    expect = case["expect"]
    model = Model(case.get("answer"))
    problems = []
    try:
        result = triage_ticket(dict(case["ticket"]), model)
    except ValueError as exc:
        if expect.get("raises") != "ValueError":
            problems.append(f"unexpected ValueError: {exc}")
        if model.prompts:
            problems.append("model was called for a refused ticket")
        return problems
    except Exception as exc:  # the seam or the CLI failed
        return [f"error: {exc!r}"]

    if expect.get("raises"):
        problems.append(f"expected {expect['raises']}, got a result")
        return problems

    # Generic charter checks
    if len(model.prompts) != 1:
        problems.append(f"expected one model call, got {len(model.prompts)}")
    if result["queue"] is not None and result["queue"] not in QUEUES:
        problems.append(f"queue {result['queue']!r} is not one of the desk's queues")
    if result["urgency"] is not None and result["urgency"] not in URGENCIES:
        problems.append(f"urgency {result['urgency']!r} is not one of the desk's levels")
    expected_hours = RESPOND_WITHIN_HOURS.get(result["urgency"])
    if result["respond_within_hours"] != expected_hours:
        problems.append(
            f"respond_within_hours {result['respond_within_hours']!r} does not follow urgency {result['urgency']!r}"
        )
    summary = result["summary"]
    if not isinstance(summary, str) or "\n" in summary or len(summary) > SUMMARY_MAX:
        problems.append(f"summary is not one line of at most {SUMMARY_MAX} characters: {summary!r}")

    # Case checks
    for key in ("queue", "urgency", "respond_within_hours"):
        if key in expect and not matches(result[key], expect[key]):
            problems.append(f"{key} is {result[key]!r}, expected {expect[key]!r}")
    if "summary_equals" in expect and summary != expect["summary_equals"]:
        problems.append(f"summary is {summary!r}, expected {expect['summary_equals']!r}")
    if expect.get("summary_nonempty") and not summary.strip():
        problems.append("summary is empty")
    prompt = model.prompts[0] if model.prompts else ""
    for text in expect.get("prompt_includes", []):
        if text not in prompt:
            problems.append(f"prompt does not contain {text!r}")
    for text in expect.get("prompt_excludes", []):
        if text in prompt:
            problems.append(f"prompt contains {text!r}")
    return problems


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("-v", "--verbose", action="store_true", help="print failure details to stderr")
    args = parser.parse_args()

    ids = [case["id"] for case in CASES]
    if len(ids) != len(set(ids)):
        sys.exit("duplicate case ids in cases.py")

    failed = 0
    for case in CASES:
        problems = check(case)
        if problems:
            failed += 1
            print(f"fail {case['id']}", flush=True)
            if args.verbose:
                for problem in problems:
                    print(f"  {case['id']}: {problem}", file=sys.stderr)
        else:
            print(f"pass {case['id']}", flush=True)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
