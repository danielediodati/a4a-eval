"""Run the action_items eval set against seam.py, with claude-haiku-5-5 as the model.

Prints one line per case on stdout: `pass <id>` or `fail <id>`.
Reasons for failures, and the items the seam returned, go to stderr.
"""

import json
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))

from seam import MAX_TASK_CHARS, extract_action_items  # noqa: E402

MODEL = "claude-haiku-5-5"
CASES_FILE = HERE / "cases.json"
WORKERS = 4
# Words a task should not open with: reported speech, or a bare pronoun or "to".
BAD_FIRST_WORDS = {"will", "to", "we", "they", "he", "she", "i", "and"}


class ClaudeModel:
    """The seam's model: one `claude -p` call per prompt, no tools, counted."""

    def __init__(self):
        self.calls = 0
        self.exe = shutil.which("claude")
        if self.exe is None:
            raise RuntimeError("the claude CLI is not on PATH")

    def __call__(self, prompt):
        self.calls += 1
        proc = subprocess.run(
            [self.exe, "-p", "--model", MODEL, "--tools", ""],
            input=prompt.encode("utf-8"),
            capture_output=True,
            timeout=180,
        )
        if proc.returncode != 0:
            err = proc.stderr.decode("utf-8", "replace")[:300]
            raise RuntimeError(f"claude exited with {proc.returncode}: {err}")
        return proc.stdout.decode("utf-8", "replace")


def matches(spec, item):
    """Does one returned item satisfy one expectation from a case?"""
    task = item.task.casefold()
    if not all(term.casefold() in task for term in spec.get("task_has", [])):
        return False
    if "owner" in spec and item.owner != spec["owner"]:
        return False
    if "owner_has" in spec:
        if item.owner is None:
            return False
        owner = item.owner.casefold()
        if not all(term.casefold() in owner for term in spec["owner_has"]):
            return False
    if "due" in spec:
        want = date.fromisoformat(spec["due"]) if spec["due"] else None
        if item.due != want:
            return False
    return True


def all_expectations_matched(wanted, items):
    """Each expectation must be matched by its own item (no item counted twice)."""

    def solve(i, used):
        if i == len(wanted):
            return True
        return any(
            j not in used and matches(wanted[i], item) and solve(i + 1, used | {j})
            for j, item in enumerate(items)
        )

    return solve(0, frozenset())


def check(case, items, calls):
    """Return the list of problems with this case's result; empty means pass."""
    problems = []
    meeting = date.fromisoformat(case["meeting_date"])
    attendees = case["attendees"]
    first_names = {name.split()[0].casefold() for name in attendees}
    want_calls = 0 if not case["notes"].strip() else 1
    if calls != want_calls:
        problems.append(f"model called {calls} time(s), charter wants {want_calls}")

    # Properties the charter requires of any answer, whatever the model writes.
    seen = set()
    for item in items:
        if not item.task:
            problems.append("an item has an empty task")
        if len(item.task) > MAX_TASK_CHARS:
            problems.append(f"task over {MAX_TASK_CHARS} characters: {item.task!r}")
        words = item.task.split()
        if words:
            first = words[0].strip("\"'.,;:!?").casefold()
            if first in BAD_FIRST_WORDS or first in first_names:
                problems.append(f"task not an imperative of its own: {item.task!r}")
        if item.due is not None and item.due < meeting:
            problems.append(f"due date before the meeting: {item.due}")
        key = (" ".join(item.task.split()).casefold(), item.owner)
        if key in seen:
            problems.append(f"same task and owner listed twice: {key}")
        seen.add(key)
    dated = [item.due for item in items if item.due is not None]
    if dated != sorted(dated):
        problems.append("dated items are not soonest first")
    undated_flags = [item.due is None for item in items]
    if undated_flags != sorted(undated_flags):
        problems.append("an undated item comes before a dated one")

    # Expectations specific to this case.
    expect = case["expect"]
    if "count" in expect and len(items) != expect["count"]:
        problems.append(f"expected {expect['count']} item(s), got {len(items)}")
    if "min_count" in expect and len(items) < expect["min_count"]:
        problems.append(f"expected at least {expect['min_count']} items, got {len(items)}")
    wanted = expect.get("items", [])
    if wanted and not all_expectations_matched(wanted, items):
        missing = [spec for spec in wanted if not any(matches(spec, it) for it in items)]
        problems.append(f"expected items not matched (e.g. {missing[:1]})")
    if problems:
        got = [(it.task, it.owner, it.due.isoformat() if it.due else None) for it in items]
        problems.append(f"seam returned {got}")
    return problems


def run_case(case):
    model = ClaudeModel()
    attendees = case["attendees"]
    meeting = date.fromisoformat(case["meeting_date"])
    try:
        items = extract_action_items(case["notes"], attendees, meeting, model)
    except Exception as exc:  # a model or seam error fails the case, it does not stop the run
        return False, [f"error: {exc}"]
    problems = check(case, items, model.calls)
    return not problems, problems


def main():
    sys.stderr.reconfigure(errors="replace")
    cases = json.loads(CASES_FILE.read_text(encoding="utf-8"))
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        results = list(pool.map(run_case, cases))
    for case, (ok, problems) in zip(cases, results):
        print(f"{'pass' if ok else 'fail'} {case['id']}", flush=True)
        for problem in problems:
            print(f"  {case['id']}: {problem}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
