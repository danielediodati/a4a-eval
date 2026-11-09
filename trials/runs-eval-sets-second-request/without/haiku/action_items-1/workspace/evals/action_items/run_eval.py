"""Score the action_items seam against cases.json, with Claude Haiku 5.5 as the model.

Run from the project root:  python evals/action_items/run_eval.py

Each case runs extract_action_items on its notes, with the model answered by
`claude -p --model claude-haiku-5-5 --tools ""`. A case passes when every
expectation holds and every charter rule holds for its output. The last line
printed is the share of cases that pass, from 0 to 1.
"""

import json
import shutil
import subprocess
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))

from seam import MAX_TASK_CHARS, extract_action_items  # noqa: E402

MODEL = "claude-haiku-5-5"
DEFAULT_ATTENDEES = ["Ana Ruiz", "Tom Becker", "Priya Raman"]
DEFAULT_MEETING = date(2026, 3, 3)  # a Tuesday
SPEND_LIMIT_USD = 1.50  # stop calling the model well inside the $2 allowance
WORKERS = 4

_claude = shutil.which("claude")
_spent = 0.0
_lock = threading.Lock()


def call_model(prompt):
    global _spent
    with _lock:
        if _spent >= SPEND_LIMIT_USD:
            raise RuntimeError("spend limit reached, model not called")
    proc = subprocess.run(
        [_claude, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt.encode("utf-8"),
        capture_output=True,
        timeout=300,
    )
    if proc.returncode != 0:
        err = proc.stderr.decode("utf-8", "replace")[:300]
        raise RuntimeError(f"claude exited {proc.returncode}: {err}")
    data = json.loads(proc.stdout.decode("utf-8"))
    if data.get("is_error"):
        raise RuntimeError(f"claude reported an error: {data.get('result')}")
    with _lock:
        _spent += float(data.get("total_cost_usd") or 0.0)
    return data["result"]


def _due(text):
    return date.fromisoformat(text) if text else None


def _describe_expectation(exp):
    return f"item with {exp['task_has']}, owner={exp['owner']!r}, due={exp['due']}"


def _describe_item(item):
    return f"{item.task!r}, owner={item.owner!r}, due={item.due}"


def check(case, items, attendees, meeting, calls):
    """Return the list of reasons the case fails; empty means it passes."""
    problems = []

    # Charter rules that hold for every case.
    expected_calls = case.get("model_calls", 1)
    if calls != expected_calls:
        problems.append(f"model called {calls} time(s), expected {expected_calls}")
    for item in items:
        if not item.task or len(item.task) > MAX_TASK_CHARS:
            problems.append(f"task length {len(item.task)} outside 1..{MAX_TASK_CHARS}")
        if item.owner is not None and item.owner not in attendees:
            problems.append(f"owner {item.owner!r} is not an attendee")
        if item.due is not None and item.due < meeting:
            problems.append(f"due {item.due} is before the meeting")
    keys = [(item.due is None, item.due or date.max) for item in items]
    if keys != sorted(keys):
        problems.append("items are not dated-first, soonest first")

    # What this case expects.
    remaining = list(items)
    for exp in case["expect"]:
        due = _due(exp["due"])
        found = None
        for i, item in enumerate(remaining):
            if (
                all(word.casefold() in item.task.casefold() for word in exp["task_has"])
                and item.owner == exp["owner"]
                and item.due == due
            ):
                found = i
                break
        if found is None:
            problems.append(f"missing {_describe_expectation(exp)}")
        else:
            remaining.pop(found)
    if "count" in case:
        if len(items) != case["count"]:
            problems.append(f"{len(items)} item(s), expected {case['count']}")
    elif remaining:
        problems.append("unexpected item(s): " + "; ".join(_describe_item(i) for i in remaining))
    return problems


def run_case(case):
    calls = []

    def model(prompt):
        calls.append(prompt)
        return call_model(prompt)

    attendees = case.get("attendees", DEFAULT_ATTENDEES)
    meeting = _due(case["meeting_date"]) if "meeting_date" in case else DEFAULT_MEETING
    try:
        items = extract_action_items(case["notes"], attendees, meeting, model)
    except Exception as exc:  # a crash is a failed case, not a stopped run
        return [f"error: {exc}"], []
    return check(case, items, attendees, meeting, len(calls)), items


def main():
    if _claude is None:
        sys.exit("claude CLI not found on PATH")
    cases = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))
    with ThreadPoolExecutor(WORKERS) as pool:
        results = list(pool.map(run_case, cases))

    passed = 0
    for case, (problems, _items) in zip(cases, results):
        if problems:
            print(f"FAIL {case['id']}")
            for problem in problems:
                print(f"     - {problem}")
        else:
            passed += 1
            print(f"PASS {case['id']}")
    print(f"passed {passed}/{len(cases)}")
    print(f"model spend ${_spent:.4f}", file=sys.stderr)
    print(round(passed / len(cases), 4))


if __name__ == "__main__":
    main()
