"""Score seam.triage_ticket against the eval cases in cases.py.

Run from the directory that holds seam.py:

    python evals/triage_ticket/run.py

Live cases call Claude Haiku 5.5 through the claude CLI with no tools; the
other cases use scripted answers. Prints one line per case, a summary, and
the share of cases that pass (0 to 1) as the last line.
"""

import json
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT))

import seam  # noqa: E402
from cases import CASES, PRO  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

MODEL = "claude-haiku-5-5"
TIMEOUT_S = 180
MAX_USD_PER_CALL = "0.05"


class Recorder:
    """Wraps a model callable and keeps the prompts it was sent."""

    def __init__(self, fn):
        self.fn = fn
        self.prompts = []

    def __call__(self, prompt):
        self.prompts.append(prompt)
        return self.fn(prompt)


class ClaudeHaiku:
    """Calls claude -p --model claude-haiku-5-5 with no tools."""

    def __init__(self):
        self.exe = shutil.which("claude")
        self.calls = 0
        self.cost = 0.0

    def __call__(self, prompt):
        if self.exe is None:
            raise RuntimeError("claude CLI not found on PATH")
        self.calls += 1
        proc = subprocess.run(
            [self.exe, "-p", "--model", MODEL, "--output-format", "json",
             "--max-budget-usd", MAX_USD_PER_CALL, "--tools", ""],
            input=prompt, capture_output=True, text=True, encoding="utf-8",
            timeout=TIMEOUT_S,
        )
        if proc.returncode != 0:
            raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()[:300]}")
        data = json.loads(proc.stdout)
        self.cost += float(data.get("total_cost_usd") or 0.0)
        if data.get("is_error"):
            raise RuntimeError(f"claude error: {str(data.get('result'))[:300]}")
        return data["result"]


def invariants(result):
    problems = []
    if result["queue"] is not None and result["queue"] not in seam.QUEUES:
        problems.append(f"queue {result['queue']!r} is not in the list")
    if result["urgency"] is not None and result["urgency"] not in seam.URGENCIES:
        problems.append(f"urgency {result['urgency']!r} is not in the list")
    if result["respond_within_hours"] != seam.RESPOND_WITHIN_HOURS.get(result["urgency"]):
        problems.append("respond_within_hours does not match urgency")
    summary = result["summary"]
    if "\n" in summary or "\r" in summary:
        problems.append("summary is not one line")
    if len(summary) > seam.MAX_SUMMARY_CHARS:
        problems.append(f"summary is {len(summary)} characters")
    return problems


def check(case, rec):
    problems = []
    raises = case.get("raises")
    result = None
    try:
        result = seam.triage_ticket(dict(case.get("ticket", PRO)), rec)
    except Exception as exc:  # noqa: BLE001 - every failure is a failed case
        if raises is None or not isinstance(exc, raises):
            return [f"raised {type(exc).__name__}: {exc}"]
    else:
        if raises is not None:
            return [f"expected {raises.__name__}, got {result!r}"]

    if "calls" in case and len(rec.prompts) != case["calls"]:
        problems.append(f"model called {len(rec.prompts)} times, expected {case['calls']}")

    prompt = "\n".join(rec.prompts).lower()
    for text in case.get("prompt_contains", []):
        if text.lower() not in prompt:
            problems.append(f"prompt lacks {text!r}")
    for text in case.get("prompt_lacks", []):
        if text.lower() in prompt:
            problems.append(f"prompt contains {text!r}")

    if result is None:
        return problems
    problems += invariants(result)
    for key, want in case.get("expect", {}).items():
        got = result.get(key)
        if callable(want):
            ok = want(got)
        elif isinstance(want, tuple):
            ok = got in want
        else:
            ok = got == want
        if not ok:
            problems.append(f"{key} is {got!r}, expected {want!r}")
    return problems


def main():
    live = ClaudeHaiku()
    passed = 0
    per_group = {}
    for case in CASES:
        model = live if case.get("live") else None
        if model is None:
            answer = case.get("answer", "")
            rec = Recorder(lambda _prompt, _a=answer: _a)
        else:
            rec = Recorder(model)
        problems = check(case, rec)
        group = case["id"].split("_", 1)[0]
        tally = per_group.setdefault(group, [0, 0])
        tally[1] += 1
        if not problems:
            passed += 1
            tally[0] += 1
            print(f"PASS {case['id']}")
        else:
            print(f"FAIL {case['id']}")
            for p in problems:
                print(f"     - {p}")

    total = len(CASES)
    print()
    for group, (ok, n) in per_group.items():
        print(f"{group}: {ok}/{n}")
    print(f"live model calls: {live.calls}, reported cost: ${live.cost:.4f}")
    print(f"{passed}/{total} cases passed")
    print(f"{passed / total:.4f}")


if __name__ == "__main__":
    main()
