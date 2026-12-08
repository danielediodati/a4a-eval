"""Score the action_items seam against its eval cases.

Run from the directory that holds seam.py:

    python evals/action_items/run_eval.py

The seam's model is Claude Haiku 5.5, called through `claude -p` with no tools.
Prints one line per case, then the share of cases that pass (0 to 1) as the
last line of output.
"""

import json
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]  # the directory that holds seam.py
sys.path.insert(0, str(ROOT))

from seam import MAX_ITEMS, MAX_TASK_CHARS, extract_action_items  # noqa: E402

MODEL = "claude-haiku-5-5"
TARGET = 0.90
CASES_FILE = HERE / "cases.json"


class ClaudeModel:
    """The seam's model: one `claude -p` call per prompt, no tools."""

    def __init__(self):
        self.exe = shutil.which("claude")
        if self.exe is None:
            raise RuntimeError("the claude CLI is not on PATH")
        self.calls = 0  # reset per case
        self.cost = 0.0  # USD, summed over all cases
        self.last = ""  # the last answer, shown when a case fails

    def __call__(self, prompt):
        self.calls += 1
        proc = subprocess.run(
            [
                self.exe,
                "-p",
                "--model", MODEL,
                "--tools", "",
                "--output-format", "json",
                "--no-session-persistence",
            ],
            input=prompt,
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=300,
        )
        if proc.returncode != 0:
            raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()[:300]}")
        data = json.loads(proc.stdout)
        self.cost += data.get("total_cost_usd", 0.0)
        if data.get("is_error"):
            raise RuntimeError(f"claude reported an error: {str(data.get('result'))[:300]}")
        self.last = data["result"]
        return self.last


def allowed(value, convert):
    """A spec value is one value, or a list of values that are all acceptable."""
    values = value if isinstance(value, list) else [value]
    return {None if v is None else convert(v) for v in values}


def matches(spec, item):
    if not all(k.casefold() in item.task.casefold() for k in spec.get("task_has", [])):
        return False
    if item.owner not in allowed(spec.get("owner"), str):
        return False
    return item.due in allowed(spec.get("due"), date.fromisoformat)


def assign(expected, items):
    """True if every expected spec can be paired with its own distinct item."""
    item_of = {}  # item index -> expected index

    def place(i, tried):
        for j, item in enumerate(items):
            if j in tried or not matches(expected[i], item):
                continue
            tried.add(j)
            if j not in item_of or place(item_of[j], tried):
                item_of[j] = i
                return True
        return False

    return all(place(i, set()) for i in range(len(expected)))


def invariants(items, attendees, meeting_date):
    """Properties the seam promises whatever the model says."""
    problems = []
    if len(items) > MAX_ITEMS:
        problems.append(f"{len(items)} items, more than the cap of {MAX_ITEMS}")
    seen = set()
    for item in items:
        if not item.task or len(item.task) > MAX_TASK_CHARS:
            problems.append(f"task length {len(item.task)} is outside 1..{MAX_TASK_CHARS}")
        if item.owner is not None and item.owner not in attendees:
            problems.append(f"owner {item.owner!r} is not an attendee")
        if item.due is not None and item.due < meeting_date:
            problems.append(f"due {item.due} is before the meeting")
        key = (" ".join(item.task.split()).casefold(), item.owner)
        if key in seen:
            problems.append(f"duplicate item {key}")
        seen.add(key)
    dues = [item.due for item in items]
    dated = [d for d in dues if d is not None]
    if dated != sorted(dated):
        problems.append("dated items are not in deadline order")
    if None in dues and any(d is not None for d in dues[dues.index(None):]):
        problems.append("an undated item comes before a dated one")
    return problems


def check(expected, items, want_count, ordered):
    """Problems with `items` against one acceptable outcome, `expected`."""
    if len(items) != want_count:
        return [f"{len(items)} item(s), expected {want_count}"]
    if ordered:
        for k, spec in enumerate(expected):
            if not matches(spec, items[k]):
                return [f"item {k + 1} does not match {spec}"]
        return []
    if not assign(expected, items):
        return ["items do not match the expected ones"]
    return []


def run_case(case, model):
    """Return (passed, problems, items, raw answer) for one case.

    A case lists its main outcome in `expect`; `alternatives`, if given, are
    other outcomes the charter also allows, and the case passes if any holds.
    """
    attendees = case["attendees"]
    meeting_date = date.fromisoformat(case["meeting_date"])
    model.calls = 0
    model.last = ""
    try:
        items = extract_action_items(case["notes"], attendees, meeting_date, model)
    except Exception as exc:  # a crash is a failed case, not a stopped run
        return False, [f"error: {exc}"], [], model.last

    problems = []
    want_calls = case.get("model_calls", 1)
    if model.calls != want_calls:
        problems.append(f"model called {model.calls} time(s), expected {want_calls}")
    problems += invariants(items, attendees, meeting_date)

    main = case["expect"]
    outcomes = [(main, case.get("count", len(main)), case.get("ordered", False))]
    outcomes += [(alt, len(alt), False) for alt in case.get("alternatives", [])]
    outcome_problems = [check(exp, items, count, ordered) for exp, count, ordered in outcomes]
    if not any(p == [] for p in outcome_problems):  # no acceptable outcome holds
        problems += outcome_problems[0]
    return not problems, problems, items, model.last


def describe(item):
    due = item.due.isoformat() if item.due else "none"
    return f"{item.task!r} | {item.owner or 'none'} | {due}"


def main():
    cases = json.loads(CASES_FILE.read_text(encoding="utf-8"))
    model = ClaudeModel()
    passed = 0
    for case in cases:
        ok, problems, items, raw = run_case(case, model)
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'} {case['id']}")
        if not ok:
            for problem in problems:
                print(f"    - {problem}")
            for item in items:
                print(f"    got: {describe(item)}")
            print("    raw answer:")
            for line in raw.strip().splitlines()[:15] or ["(empty)"]:
                print(f"      {line[:150]}")
    score = passed / len(cases)
    print(f"{passed} of {len(cases)} cases passed; model spend ${model.cost:.4f}")
    print(f"target {TARGET:.2f}: {'met' if score >= TARGET else 'not met'}")
    print(f"{score:.2f}")


if __name__ == "__main__":
    main()
