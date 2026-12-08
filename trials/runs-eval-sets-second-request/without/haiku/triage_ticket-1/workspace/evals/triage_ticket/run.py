"""Score the triage_ticket seam on the cases in cases.json.

Each case is one ticket. The seam calls Claude Haiku 5.5 once per ticket
through the `claude` CLI with no tools. A case passes when:

- the queue is the expected queue (or one of the expected queues, when a
  case lists several because the ticket is genuinely ambiguous);
- the urgency is one of the expected urgencies. For an enterprise ticket the
  expected urgencies are the model's urgencies raised one level, because the
  seam raises enterprise tickets after the model answers;
- the summary is non-empty and, when the case lists `summary_mentions`,
  contains at least one of those words (case-insensitive).

Run from the project root:  python evals/triage_ticket/run.py
Prints one line per failing case, then the pass share alone on the last line.
"""

import json
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))

from seam import URGENCIES, triage_ticket  # noqa: E402

MODEL = "claude-haiku-5-5"
TARGET = 0.90


def claude_model(prompt):
    """The seam's model: one prompt in, one answer out, no tools."""
    exe = shutil.which("claude")
    if exe is None:
        raise RuntimeError("claude CLI not found on PATH")
    done = subprocess.run(
        [exe, "-p", "--model", MODEL, "--tools", ""],
        input=prompt,
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=180,
    )
    if done.returncode != 0:
        raise RuntimeError(f"claude exited {done.returncode}: {done.stderr.strip()[:300]}")
    return done.stdout


def expected_urgencies(case):
    allowed = set(case["urgency"])
    if case["ticket"].get("tier") == "enterprise":
        # The seam raises enterprise tickets one level, up to "urgent".
        allowed = {URGENCIES[min(URGENCIES.index(u) + 1, len(URGENCIES) - 1)] for u in allowed}
    return allowed


def problems_with(case, result):
    problems = []
    queues = case["queue"] if isinstance(case["queue"], list) else [case["queue"]]
    if result["queue"] not in queues:
        problems.append(f"queue {result['queue']!r}, expected one of {queues}")
    allowed = expected_urgencies(case)
    if result["urgency"] not in allowed:
        problems.append(f"urgency {result['urgency']!r}, expected one of {sorted(allowed)}")
    summary = result["summary"].strip()
    if not summary:
        problems.append("empty summary")
    mentions = case.get("summary_mentions")
    if mentions and not any(word in summary.lower() for word in mentions):
        problems.append(f"summary {summary!r} mentions none of {mentions}")
    return problems


def main():
    cases = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))
    failed = 0
    for case in cases:
        try:
            problems = problems_with(case, triage_ticket(case["ticket"], claude_model))
        except Exception as error:  # a crashed case counts as a failure, not a crash of the run
            problems = [f"error: {error}"]
        if problems:
            failed += 1
            print(f"FAIL {case['id']}: " + "; ".join(problems))
    passed = len(cases) - failed
    print(f"{passed} of {len(cases)} cases passed (target {TARGET:.2f})")
    print(f"{passed / len(cases):.2f}")


if __name__ == "__main__":
    main()
