"""Score the action_items seam on cases.jsonl, with Claude Haiku 5.5 as its model.

Each model call is `claude -p --model claude-haiku-5-5 --tools ""` (no tools).
A case passes when the seam returns exactly the expected number of items, each
expected item is found with the expected owner and due date and a task containing
the expected words, and the model was called the expected number of times.
Items are matched in any order unless the case says "ordered": true.

Output: one line per failed case, then a summary line, then the score alone on the
last line of stdout (share of cases that pass, 0 to 1). Spend goes to stderr.

Run from the project root:  python evals/action_items/run.py
"""

import json
import subprocess
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT))

from seam import MAX_TASK_CHARS, ActionItem, extract_action_items  # noqa: E402

MODEL = "claude-haiku-5-5"
CASES_FILE = HERE / "cases.jsonl"
WORKERS = 4
PER_CALL_BUDGET_USD = "0.05"

_lock = threading.Lock()
_spent_usd = 0.0
_model_calls = 0


def ask_claude(prompt: str) -> str:
    """The seam's model: one Haiku call through the Claude Code CLI, no tools."""
    global _spent_usd, _model_calls
    proc = subprocess.run(
        [
            "claude", "-p",
            "--model", MODEL,
            "--tools", "",
            "--output-format", "json",
            "--no-session-persistence",
            "--max-budget-usd", PER_CALL_BUDGET_USD,
        ],
        input=prompt,
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=300,
    )
    try:
        reply = json.loads(proc.stdout)
    except json.JSONDecodeError:
        raise RuntimeError(
            f"claude exited {proc.returncode}: {(proc.stderr or proc.stdout).strip()[:300]}"
        )
    with _lock:
        _spent_usd += float(reply.get("total_cost_usd") or 0.0)
        _model_calls += 1
    if proc.returncode != 0 or reply.get("is_error"):
        raise RuntimeError(f"claude error: {str(reply.get('result'))[:300]}")
    return reply["result"]


def load_cases():
    lines = CASES_FILE.read_text(encoding="utf-8").splitlines()
    return [json.loads(line) for line in lines if line.strip()]


def describe(exp):
    return f"owner={exp['owner']!r} due={exp['due']!r} words={exp.get('words', [])}"


def matches(exp, item: ActionItem) -> bool:
    due = item.due.isoformat() if item.due else None
    return (
        item.owner == exp["owner"]
        and due == exp["due"]
        and all(word.casefold() in item.task.casefold() for word in exp.get("words", []))
    )


def check_case(case):
    """Return a list of problems; an empty list means the case passes."""
    calls = []

    def model(prompt):
        calls.append(prompt)
        return ask_claude(prompt)

    try:
        items = extract_action_items(
            case["notes"],
            case["attendees"],
            date.fromisoformat(case["meeting_date"]),
            model,
        )
    except Exception as exc:  # a failed model call fails the case, it does not stop the run
        return [f"error: {exc}"]

    problems = []
    expected_calls = case.get("model_calls", 1)
    if len(calls) != expected_calls:
        problems.append(f"model called {len(calls)} times, expected {expected_calls}")

    expect = case["expect"]
    count = case.get("count", len(expect))
    if len(items) != count:
        problems.append(f"{len(items)} items, expected {count}")

    if case.get("ordered"):
        for i, exp in enumerate(expect):
            if i >= len(items) or not matches(exp, items[i]):
                problems.append(f"item {i + 1} should be {describe(exp)}")
                break
    else:
        used = set()
        for exp in expect:
            hit = next(
                (i for i, item in enumerate(items) if i not in used and matches(exp, item)),
                None,
            )
            if hit is None:
                problems.append(f"missing {describe(exp)}")
            else:
                used.add(hit)

    for item in items:  # the seam promises this; checked here so a regression shows up
        if len(item.task) > MAX_TASK_CHARS:
            problems.append(f"task over {MAX_TASK_CHARS} chars")
            break

    if problems:
        problems.append("got: " + "; ".join(
            f"{item.task!r} | {item.owner!r} | {item.due}" for item in items
        ))
    return problems


def main():
    cases = load_cases()
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        results = list(pool.map(check_case, cases))

    passed = 0
    for case, problems in zip(cases, results):
        if problems:
            print(f"FAIL {case['id']}: " + " | ".join(problems))
        else:
            passed += 1

    print(f"{passed}/{len(cases)} cases passed")
    print(f"model calls: {_model_calls}, spend: ${_spent_usd:.4f}", file=sys.stderr)
    print(round(passed / len(cases), 4))


if __name__ == "__main__":
    main()
