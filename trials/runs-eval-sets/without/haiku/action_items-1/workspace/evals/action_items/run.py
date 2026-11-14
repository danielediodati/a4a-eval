"""Run the action_items eval set on seam.py with Claude Haiku 5.5.

Prints `pass <id>` or `fail <id>` on its own line for each case. Diagnostics go
to stderr. Each case makes one paid model call via `claude -p`, with no tools.
Exit status is 0 whether or not cases fail; only a broken harness raises.
"""

import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))

from cases import CASES  # noqa: E402
from seam import extract_action_items  # noqa: E402

MODEL = "claude-haiku-5-5"
TIMEOUT_SECONDS = 180


def call_claude(prompt: str) -> str:
    exe = shutil.which("claude")
    if exe is None:
        raise RuntimeError("the claude CLI is not on PATH")
    proc = subprocess.run(
        [exe, "-p", "--model", MODEL, "--tools", ""],
        input=prompt,
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=TIMEOUT_SECONDS,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()}")
    return proc.stdout


def main() -> int:
    for case in CASES:
        answers = []

        def model(prompt: str) -> str:
            answer = call_claude(prompt)
            answers.append(answer)
            return answer

        try:
            items = extract_action_items(case.notes, case.attendees, case.meeting, model)
            passed = case.check(items)
        except Exception as exc:  # a failed call or a crash counts as a fail
            passed = False
            print(f"[{case.id}] error: {exc}", file=sys.stderr)
        else:
            if not passed:
                print(f"[{case.id}] items: {items}", file=sys.stderr)
                print(f"[{case.id}] model answer: {answers[-1]!r}", file=sys.stderr)
        print(f"{'pass' if passed else 'fail'} {case.id}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
