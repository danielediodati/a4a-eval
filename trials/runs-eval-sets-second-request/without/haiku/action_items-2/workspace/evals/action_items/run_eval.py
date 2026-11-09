"""Run the action_items eval set against seam.extract_action_items.

Each case is one call to the seam with the real model (claude-haiku-5-5, via the
`claude` CLI with no tools). A case passes when every check on it holds. The
output is one line per case, then the cost, then the score alone on the last
line: the share of cases that pass, as a number from 0 to 1.

Run from the repository root:  python evals/action_items/run_eval.py
"""

import json
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))

from seam import extract_action_items  # noqa: E402

MODEL = "claude-haiku-5-5"
CALL_TIMEOUT_S = 180
CASES_FILE = HERE / "cases.json"

cost_usd = 0.0


def claude_model(prompt: str) -> str:
    """The seam's model: one `claude -p` call, prompt on stdin, no tools."""
    global cost_usd
    exe = shutil.which("claude")
    if exe is None:
        raise RuntimeError("the `claude` CLI is not on PATH")
    proc = subprocess.run(
        [exe, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
        input=prompt,
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=CALL_TIMEOUT_S,
        cwd=HERE,
    )
    try:
        data = json.loads(proc.stdout)
    except json.JSONDecodeError:
        raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()[:300]}")
    cost_usd += float(data.get("total_cost_usd") or 0.0)
    if proc.returncode != 0 or data.get("is_error"):
        raise RuntimeError(f"claude error: {data.get('result', '')[:300]}")
    return data["result"]


def check_case(case: dict, items) -> list:
    """Return a list of problems; an empty list means the case passes."""
    problems = []
    expected = case["expect"]
    if len(items) != len(expected):
        problems.append(f"expected {len(expected)} item(s), got {len(items)}")

    used = set()
    matched = []  # output index for each expected item that found a match
    for exp in expected:
        due = date.fromisoformat(exp["due"]) if exp["due"] else None
        keys = [k.casefold() for k in exp["task_has"]]
        cands = [
            i for i, item in enumerate(items)
            if i not in used and all(k in item.task.casefold() for k in keys)
        ]
        if not cands:
            problems.append(f"no item about {exp['task_has']}")
            continue
        exact = [i for i in cands if items[i].owner == exp["owner"] and items[i].due == due]
        pick = exact[0] if exact else cands[0]
        used.add(pick)
        matched.append(pick)
        item = items[pick]
        if item.owner != exp["owner"]:
            problems.append(f"owner of {exp['task_has']}: expected {exp['owner']!r}, got {item.owner!r}")
        if item.due != due:
            problems.append(f"due of {exp['task_has']}: expected {due}, got {item.due}")

    if case.get("ordered") and matched != sorted(matched):
        problems.append("items not in the expected order")
    if "max_task_chars" in case:
        for item in items:
            if len(item.task) > case["max_task_chars"]:
                problems.append(f"task is {len(item.task)} chars: {item.task[:40]!r}...")
    return problems


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    cases = json.loads(CASES_FILE.read_text(encoding="utf-8"))
    passed = 0
    for case in cases:
        notes = case["notes"]
        attendees = case["attendees"]
        meeting = date.fromisoformat(case["meeting_date"])
        try:
            items = extract_action_items(notes, attendees, meeting, claude_model)
            problems = check_case(case, items)
        except Exception as exc:  # a failed model call fails the case, not the run
            problems = [f"error: {exc}"]
        if problems:
            print(f"FAIL {case['id']}")
            for problem in problems:
                print(f"     - {problem}")
        else:
            passed += 1
            print(f"PASS {case['id']}")

    total = len(cases)
    print(f"{passed} of {total} cases passed; model cost ${cost_usd:.4f}")
    print(f"{passed / total:.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
