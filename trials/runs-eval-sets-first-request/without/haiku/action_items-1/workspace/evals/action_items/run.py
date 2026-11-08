"""Score seam.extract_action_items against evals/action_items/cases.json.

The seam's model is Claude Haiku 5.5, called through the Claude Code CLI with
no tools. Each case passes when every expected action item is matched exactly
once and the seam returns no extra items. The last line printed is the share
of cases that pass, from 0 to 1.

Run from the project root:  python evals/action_items/run.py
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

from seam import ActionItem, extract_action_items  # noqa: E402

MODEL = "claude-haiku-5-5"
CASES = HERE / "cases.json"
TIMEOUT_SECONDS = 180

_claude = shutil.which("claude")
total_cost = 0.0


def claude_model(prompt: str) -> str:
    """The seam's model: one Haiku 5.5 call through the Claude CLI, no tools."""
    global total_cost
    if _claude is None:
        raise RuntimeError("the `claude` command was not found on PATH")
    proc = subprocess.run(
        [_claude, "-p", "--model", MODEL, "--tools", "",
         "--no-session-persistence", "--output-format", "json"],
        input=prompt,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=TIMEOUT_SECONDS,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()[:300]}")
    payload = json.loads(proc.stdout)
    total_cost += float(payload.get("total_cost_usd") or 0.0)
    if payload.get("is_error"):
        raise RuntimeError(f"claude reported an error: {str(payload.get('result'))[:300]}")
    return payload["result"]


def matches(expected: dict, item: ActionItem) -> bool:
    task = item.task.casefold()
    if not all(word.casefold() in task for word in expected["task_has"]):
        return False
    if item.owner != expected["owner"]:
        return False
    want_due = expected["due"]
    got_due = item.due.isoformat() if item.due else None
    return got_due == want_due


def grade(expected: list, got: list) -> bool:
    """True when every expected item is matched once and nothing is left over."""
    if len(expected) != len(got):
        return False
    unused = list(got)
    for exp in expected:
        hit = next((i for i, item in enumerate(unused) if matches(exp, item)), None)
        if hit is None:
            return False
        unused.pop(hit)
    return True


def describe(items: list) -> str:
    if not items:
        return "    (no items)"
    return "\n".join(
        f"    - task={item.task!r} owner={item.owner!r} due={item.due}" for item in items
    )


def main() -> int:
    data = json.loads(CASES.read_text(encoding="utf-8"))
    cases = data["cases"]
    passed = 0

    for case in cases:
        meeting = date.fromisoformat(case["meeting_date"])
        try:
            got = extract_action_items(
                case["notes"], case["attendees"], meeting, claude_model
            )
            ok = grade(case["expect"], got)
            detail = describe(got)
        except Exception as exc:  # a failed call fails the case, the run goes on
            ok = False
            detail = f"    error: {exc}"
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  {case['id']}")
        if not ok:
            expected = [
                f"    - task_has={e['task_has']} owner={e['owner']!r} due={e['due']!r}"
                for e in case["expect"]
            ]
            print("  expected:\n" + ("\n".join(expected) or "    (no items)"))
            print("  got:\n" + detail)

    print(f"model calls cost ${total_cost:.5f}")
    print(f"{passed}/{len(cases)} cases passed")
    print(f"{passed / len(cases):.4f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
