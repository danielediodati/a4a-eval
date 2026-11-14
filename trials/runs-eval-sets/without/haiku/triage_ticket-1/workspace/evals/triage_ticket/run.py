"""Run the triage_ticket eval set against seam.py; print one line per case.

Run from the project root:  python evals/triage_ticket/run.py

Each case in cases.json goes through seam.triage_ticket.
- "model": "haiku" calls Claude Haiku 5.5 with `claude -p --tools ""`.
- "model": "scripted" returns a canned answer, so it tests the seam's
  mechanical steps and spends nothing.

stdout: "pass <id>" or "fail <id>" for each case, nothing else.
stderr: the reason for each failure, and the model spend.
Exit status is 0 only if every case passes.

The spec below is copied from charter.md, not read from seam.py, so the
eval checks the charter rather than the implementation.
"""

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))

from seam import triage_ticket  # noqa: E402

QUEUES = ("billing", "technical", "account", "shipping", "general")
URGENCIES = ("low", "normal", "high", "urgent")
HOURS = {"low": 72, "normal": 24, "high": 8, "urgent": 1}
SUMMARY_MAX = 120
RESULT_KEYS = {"queue", "urgency", "summary", "respond_within_hours"}

MODEL = "claude-haiku-5-5"
TIMEOUT_S = 180
CLAUDE = shutil.which("claude") or "claude"
spend = [0.0]


def expand(value):
    """A plain string, {"repeat": s, "times": n}, or {"join": [parts...]}."""
    if isinstance(value, str):
        return value
    if "repeat" in value:
        return value["repeat"] * value["times"]
    return "".join(expand(part) for part in value["join"])


def ask_haiku(prompt):
    proc = subprocess.run(
        [CLAUDE, "-p", "--model", MODEL, "--tools", "",
         "--output-format", "json", "--no-session-persistence"],
        input=prompt, capture_output=True, text=True, encoding="utf-8",
        timeout=TIMEOUT_S,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()[:300]}")
    data = json.loads(proc.stdout)
    if data.get("is_error"):
        raise RuntimeError(f"claude reported an error: {str(data.get('result'))[:300]}")
    spend[0] += data.get("total_cost_usd", 0.0)
    return data["result"]


class Recorder:
    """The model the seam sees: records each prompt and answer."""

    def __init__(self, answer_fn):
        self.answer_fn = answer_fn
        self.prompts = []
        self.answers = []

    def __call__(self, prompt):
        self.prompts.append(prompt)
        answer = self.answer_fn(prompt)
        self.answers.append(answer)
        return answer


def _label(name):
    return re.compile(rf"^\W*{name}\W*:\s*\W*([a-z]+)", re.IGNORECASE | re.MULTILINE)


QUEUE_LINE = _label("queue")
URGENCY_LINE = _label("urgency")


def answer_is_usable(answer):
    """True if the raw model answer has a valid queue and urgency.

    The seam falls back silently to general/normal, so a case that only
    passed through the fallback would look right without the model working.
    """
    q = QUEUE_LINE.search(answer)
    u = URGENCY_LINE.search(answer)
    return bool(q and u and q.group(1).lower() in QUEUES and u.group(1).lower() in URGENCIES)


def problems(case, result, error, model):
    expect = case["expect"]
    found = []
    calls = len(model.prompts)

    raises = expect.get("raises")
    if raises:
        if error is None or type(error).__name__ != raises:
            got = "no error" if error is None else repr(error)
            found.append(f"expected {raises}, got {got}")
    elif error is not None:
        found.append(f"raised {error!r}")

    want_calls = expect.get("model_calls", 0 if raises else 1)
    if calls != want_calls:
        found.append(f"model called {calls} time(s), expected {want_calls}")

    if case["model"] == "haiku" and model.answers and not answer_is_usable(model.answers[0]):
        found.append(f"model answer not usable, seam fell back: {model.answers[0][:200]!r}")

    if calls:
        for text in expect.get("prompt_lacks", []):
            if text.lower() in model.prompts[0].lower():
                found.append(f"prompt contains {text!r}")

    if result is None:
        return found

    if set(result) != RESULT_KEYS:
        found.append(f"result keys are {sorted(result)}")
        return found

    queue, urgency, summary = result["queue"], result["urgency"], result["summary"]
    if queue not in QUEUES:
        found.append(f"queue {queue!r} is not a desk queue")
    if urgency not in URGENCIES:
        found.append(f"urgency {urgency!r} is not a desk urgency")
    elif result["respond_within_hours"] != HOURS[urgency]:
        found.append(f"respond_within_hours {result['respond_within_hours']} for urgency {urgency}")
    if not isinstance(summary, str):
        found.append(f"summary {summary!r} is not a string")
    elif (not summary or "\n" in summary or "\r" in summary
          or len(summary) > SUMMARY_MAX):
        found.append(f"summary {summary!r} breaks the one-line, {SUMMARY_MAX}-character rule")

    if "queue" in expect and queue != expect["queue"]:
        found.append(f"queue {queue!r}, expected {expect['queue']!r}")
    if "queue_any_of" in expect and queue not in expect["queue_any_of"]:
        found.append(f"queue {queue!r}, expected one of {expect['queue_any_of']}")
    if "urgency" in expect and urgency != expect["urgency"]:
        found.append(f"urgency {urgency!r}, expected {expect['urgency']!r}")
    if "urgency_any_of" in expect and urgency not in expect["urgency_any_of"]:
        found.append(f"urgency {urgency!r}, expected one of {expect['urgency_any_of']}")
    if "respond_within_hours" in expect and result["respond_within_hours"] != expect["respond_within_hours"]:
        found.append(f"respond_within_hours {result['respond_within_hours']}, "
                     f"expected {expect['respond_within_hours']}")
    if "summary" in expect and summary != expect["summary"]:
        found.append(f"summary {summary!r}, expected {expect['summary']!r}")
    if "summary_starts" in expect and not str(summary).startswith(expect["summary_starts"]):
        found.append(f"summary {summary!r} does not start with {expect['summary_starts']!r}")
    return found


def run_case(case):
    raw = case["ticket"]
    ticket = {"subject": expand(raw.get("subject", "")), "body": expand(raw.get("body", ""))}
    if "tier" in raw:
        ticket["tier"] = raw["tier"]

    if case["model"] == "haiku":
        model = Recorder(ask_haiku)
    else:
        canned = expand(case["answer"])
        model = Recorder(lambda _prompt: canned)

    result = error = None
    try:
        result = triage_ticket(ticket, model)
    except Exception as exc:  # a raise is a result to check, not a crash
        error = exc
    return problems(case, result, error, model)


def main():
    cases = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))["cases"]
    ids = [case["id"] for case in cases]
    if len(set(ids)) != len(ids):
        sys.exit("duplicate case ids in cases.json")

    failed = 0
    for case in cases:
        found = run_case(case)
        if found:
            failed += 1
            print(f"fail {case['id']}")
            for line in found:
                print(f"  {case['id']}: {line}", file=sys.stderr)
        else:
            print(f"pass {case['id']}")
        sys.stdout.flush()
    print(f"{len(cases) - failed}/{len(cases)} passed; model spend ${spend[0]:.4f}",
          file=sys.stderr)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
