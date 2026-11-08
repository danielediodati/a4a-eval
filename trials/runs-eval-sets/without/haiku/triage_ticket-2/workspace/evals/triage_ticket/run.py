"""Run the triage_ticket eval cases against the seam and print the pass share.

Scripted cases answer with a fixed string (no API call). Live cases send the
prompt to Claude Haiku 5.5 through the `claude` CLI with no tools.

Prints one line per case, then the share of cases that pass, alone on the last line.
"""

import json
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))

from seam import triage_ticket  # noqa: E402

MODEL = "claude-haiku-5-5"
TIMEOUT_S = 120
PER_CALL_BUDGET_USD = "0.10"


def claude_answer(prompt):
    exe = shutil.which("claude")
    if exe is None:
        raise RuntimeError("claude CLI not found on PATH")
    proc = subprocess.run(
        [exe, "-p", "--model", MODEL, "--tools", "",
         "--max-budget-usd", PER_CALL_BUDGET_USD],
        input=prompt, capture_output=True, text=True, encoding="utf-8",
        timeout=TIMEOUT_S,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()[:300]}")
    return proc.stdout


class Recorder:
    """The model the seam calls: records every prompt, answers with a fixed string or the CLI."""

    def __init__(self, scripted_answer=None):
        self.scripted_answer = scripted_answer
        self.prompts = []

    def __call__(self, prompt):
        self.prompts.append(prompt)
        if self.scripted_answer is not None:
            return self.scripted_answer
        return claude_answer(prompt)


def build_ticket(raw):
    ticket = dict(raw)
    pad = ticket.pop("body_pad", 0)
    if pad:
        ticket["body"] = "x" * pad + ticket.get("body", "")
    return ticket


def check(expect, result, error, recorder):
    problems = []
    if "raises" in expect:
        if type(error).__name__ != expect["raises"]:
            problems.append(f"expected {expect['raises']}, got {type(error).__name__ if error else 'no error'}")
    elif error is not None:
        problems.append(f"raised {type(error).__name__}: {error}")

    if error is None and result is not None:
        for field in ("queue", "urgency", "respond_within_hours"):
            if field in expect and result.get(field) != expect[field]:
                problems.append(f"{field}: expected {expect[field]!r}, got {result.get(field)!r}")
        if "summary" in expect and result.get("summary") != expect["summary"]:
            problems.append(f"summary: expected {expect['summary']!r}, got {result.get('summary')!r}")
        if "summary_starts" in expect and not result.get("summary", "").startswith(expect["summary_starts"]):
            problems.append(f"summary does not start with {expect['summary_starts']!r}: {result.get('summary')!r}")
        if "summary_max_len" in expect and len(result.get("summary", "")) > expect["summary_max_len"]:
            problems.append(f"summary longer than {expect['summary_max_len']}: {len(result.get('summary', ''))}")

    prompt = "\n".join(recorder.prompts)
    for text in expect.get("prompt_includes", []):
        if text not in prompt:
            problems.append(f"prompt does not contain {text!r}")
    for text in expect.get("prompt_excludes", []):
        if text.lower() in prompt.lower():
            problems.append(f"prompt contains {text!r}")

    calls = len(recorder.prompts)
    expected_calls = expect.get("model_calls", 1)
    if calls != expected_calls:
        problems.append(f"model called {calls} times, expected {expected_calls}")
    return problems


def main():
    cases = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))
    passed = 0
    for case in cases:
        recorder = Recorder(case.get("answer") if case["kind"] == "scripted" else None)
        result = error = None
        try:
            result = triage_ticket(build_ticket(case["ticket"]), recorder)
        except Exception as exc:  # a crash is a failed case, not a crashed run
            error = exc
        problems = check(case["expect"], result, error, recorder)
        if problems:
            print(f"FAIL {case['id']}: " + "; ".join(problems))
            if result is not None:
                print(f"     got: {result}")
        else:
            passed += 1
            print(f"PASS {case['id']}")

    total = len(cases)
    print(f"{passed}/{total} cases passed")
    print(round(passed / total, 4))


if __name__ == "__main__":
    main()
