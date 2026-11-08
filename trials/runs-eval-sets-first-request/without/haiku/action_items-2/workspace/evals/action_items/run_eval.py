"""Score the action_items seam against cases.json.

Run from the repository root (where seam.py is):

    python evals/action_items/run_eval.py

Each case is one set of notes. The seam makes one model call per case; the
model is Claude Haiku 5.5 through `claude -p` with no tools. A case passes when
the seam returns exactly the expected items (order-free match, with the
seam's own sort order checked too). The last line printed is the share of
scored cases that pass, from 0 to 1.
"""

import json
import re
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))  # the repo root, where seam.py lives

from seam import extract_action_items  # noqa: E402

MODEL = "claude-haiku-5-5"
TARGET = 0.90
TIMEOUT_S = 180
MAX_BUDGET_USD = "0.05"  # per call; a safety cap, one call is far below it

CLAUDE = shutil.which("claude") or "claude"
spend = [0.0]


def ask_claude(prompt: str) -> str:
    """The seam's model: one prompt in, one answer out, no tools."""
    result = subprocess.run(
        [
            CLAUDE, "-p",
            "--model", MODEL,
            "--output-format", "json",
            "--max-budget-usd", MAX_BUDGET_USD,
            "--tools", "",
        ],
        input=prompt,
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=TIMEOUT_S,
    )
    if result.returncode != 0:
        raise RuntimeError(f"claude exited {result.returncode}: {result.stderr.strip()[:300]}")
    try:
        data = json.loads(result.stdout)
    except json.JSONDecodeError:
        return result.stdout  # not JSON: take the text as it is
    spend[0] += float(data.get("total_cost_usd") or 0.0)
    if data.get("is_error"):
        raise RuntimeError(f"claude reported an error: {str(data.get('result'))[:300]}")
    return str(data.get("result", ""))


def describe(items):
    return [(i.task, i.owner, i.due.isoformat() if i.due else None) for i in items]


def matches(item, expected) -> bool:
    task = item.task.lower()
    if not all(word in task for word in expected["task"]):
        return False
    if any(re.search(pattern, task) for pattern in expected.get("avoid", [])):
        return False
    if item.owner != expected["owner"]:
        return False
    due = item.due.isoformat() if item.due else None
    return due == expected["due"]


def assign(items, expected, i=0, used=frozenset()) -> bool:
    """Is there a one-to-one pairing of expected items with actual items?"""
    if i == len(expected):
        return True
    for j, item in enumerate(items):
        if j not in used and matches(item, expected[i]):
            if assign(items, expected, i + 1, used | {j}):
                return True
    return False


def grade(items, expected):
    problems = []
    if len(items) != len(expected):
        problems.append(f"{len(items)} items, expected {len(expected)}")
    # Order is the seam's job: dated items soonest first, undated last.
    seen_undated, previous = False, None
    for item in items:
        if item.due is None:
            seen_undated = True
        elif seen_undated or (previous is not None and item.due < previous):
            problems.append("dated items not sorted soonest first, undated last")
            break
        if item.due is not None:
            previous = item.due
    if not problems and not assign(items, expected):
        problems.append("items do not match the expected ones")
    if problems:
        problems.append(f"got {describe(items)}")
    return problems


def run_case(case):
    meeting = date.fromisoformat(case["meeting_date"])
    items = extract_action_items(case["notes"], case["attendees"], meeting, ask_claude)
    return grade(items, case["expect"])


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    cases = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))
    for case in cases:
        case.setdefault("attendees", ["Ana Ruiz", "Tom Becker", "Priya Raman"])
        case.setdefault("meeting_date", "2026-03-03")  # a Tuesday

    scored = [case for case in cases if case.get("scored", True)]
    passed = 0
    for case in cases:
        if not case.get("scored", True):
            print(f"SKIP {case['id']}: {case['note']}")
            continue
        try:
            problems = run_case(case)
        except Exception as error:  # a failed call fails the case, the run goes on
            problems = [f"error: {error}"]
        if problems:
            print(f"FAIL {case['id']}: " + "; ".join(problems))
        else:
            print(f"PASS {case['id']}")
            passed += 1

    score = passed / len(scored) if scored else 0.0
    verdict = "meets" if score >= TARGET else "below"
    print(f"{passed}/{len(scored)} scored cases passed; claude spend ${spend[0]:.4f}; "
          f"{verdict} the {TARGET:.2f} target")
    print(f"{score:.3f}")


if __name__ == "__main__":
    main()
