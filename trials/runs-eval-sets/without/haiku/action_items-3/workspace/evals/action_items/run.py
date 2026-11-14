"""Run the action_items eval cases against seam.extract_action_items.

Prints one line per case on stdout: `pass <id>` or `fail <id>`.
Details of failures go to stderr. Exit status is 1 if any case fails.

The seam's model is Claude Haiku 5.5, called through `claude -p` with no tools.
Run from the repository root:  python evals/action_items/run.py
"""

import os
import shutil
import subprocess
import sys
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)
sys.path.insert(0, HERE)

from cases import CASES  # noqa: E402
from seam import MAX_TASK_CHARS, extract_action_items  # noqa: E402

MODEL = "claude-haiku-5-5"
PER_CALL_BUDGET_USD = "0.05"


class ClaudeModel:
    """Callable that sends a prompt to Haiku through the claude CLI, no tools."""

    def __init__(self):
        self.exe = shutil.which("claude") or "claude"
        self.calls = 0

    def __call__(self, prompt):
        self.calls += 1
        proc = subprocess.run(
            [
                self.exe,
                "-p",
                "--model",
                MODEL,
                "--tools",
                "",
                "--max-budget-usd",
                PER_CALL_BUDGET_USD,
            ],
            input=prompt,
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=300,
        )
        if proc.returncode != 0:
            raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()}")
        return proc.stdout


def _key(text):
    return " ".join(text.split()).casefold()


def charter_rules(case, items):
    """Checks that hold for any output, from the charter's Constrained section."""
    problems = []
    for it in items:
        if not it.task or len(it.task) > MAX_TASK_CHARS:
            problems.append(f"task empty or over {MAX_TASK_CHARS} chars: {ascii(it.task)}")
        if it.owner is not None and it.owner not in case.attendees:
            problems.append(f"owner not an attendee: {ascii(it.owner)}")
        if it.due is not None and (not isinstance(it.due, date) or it.due < case.meeting):
            problems.append(f"due before the meeting or not a date: {ascii(it.due)}")
    # dated first, soonest first; undated after
    dated = [it.due for it in items if it.due is not None]
    if dated != sorted(dated):
        problems.append("dated items not in deadline order")
    seen_undated = False
    for it in items:
        if it.due is None:
            seen_undated = True
        elif seen_undated:
            problems.append("a dated item comes after an undated one")
            break
    keys = [(_key(it.task), it.owner) for it in items]
    if len(keys) != len(set(keys)):
        problems.append("same task and owner listed more than once")
    return problems


def match_expectations(case, items):
    """Greedy one-to-one match of expected items to actual items."""
    problems = []
    if len(items) != len(case.expect):
        problems.append(f"expected {len(case.expect)} items, got {len(items)}")
        return problems
    free = list(items)
    for exp in case.expect:
        hit = None
        for it in free:
            task = it.task.casefold()
            if (
                all(word in task for word in exp.keywords)
                and it.owner == exp.owner
                and it.due == exp.due
            ):
                hit = it
                break
        if hit is None:
            problems.append(
                f"no item for keywords={list(exp.keywords)} owner={exp.owner!r} due={exp.due}"
            )
        else:
            free.remove(hit)
    return problems


def run_case(case):
    model = ClaudeModel()
    items = extract_action_items(case.notes, list(case.attendees), case.meeting, model)
    problems = []
    if model.calls != case.calls:
        problems.append(f"model called {model.calls} times, expected {case.calls}")
    problems += match_expectations(case, items)
    problems += charter_rules(case, items)
    return problems, items


def main():
    failed = 0
    for case in CASES:
        try:
            problems, items = run_case(case)
        except Exception as exc:  # a crash is a failure of the case
            problems, items = [f"error: {exc!r}"], []
        if problems:
            failed += 1
            print(f"fail {case.id}")
            print(f"  {case.id}:", file=sys.stderr)
            for p in problems:
                print(f"    - {p}", file=sys.stderr)
            for it in items:
                print(f"    got: {ascii(it)}", file=sys.stderr)
        else:
            print(f"pass {case.id}")
        sys.stdout.flush()
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
