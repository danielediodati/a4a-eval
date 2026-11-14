"""Run the triage_ticket eval set on the seam and print one line per case.

Run from the project directory:  python evals/triage_ticket/run.py
Prints `pass <id>` or `fail <id>` for each case. Details of errors go to stderr.
Live cases call Claude Haiku 5.5 through `claude -p` with no tools.
"""

import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))  # so `import seam` finds the seam
sys.path.insert(0, str(HERE))

from seam import triage_ticket  # noqa: E402
from cases import CASES, Outcome  # noqa: E402

MODEL = "claude-haiku-5-5"
TIMEOUT_S = 180


def claude_model(prompt):
    exe = shutil.which("claude")
    if exe is None:
        raise RuntimeError("`claude` is not on PATH")
    proc = subprocess.run(
        [exe, "-p", "--model", MODEL, "--tools", "", "--no-session-persistence"],
        input=prompt,
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=TIMEOUT_S,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"claude exited {proc.returncode}: {proc.stderr.strip()}")
    return proc.stdout


def run_case(case):
    prompts = []
    if case.answer is None:
        inner = claude_model
    else:
        answer = case.answer
        inner = lambda _prompt: answer  # noqa: E731

    def model(prompt):
        prompts.append(prompt)
        return inner(prompt)

    try:
        return Outcome(triage_ticket(case.ticket, model), None, prompts)
    except Exception as exc:  # the seam's own errors are outcomes too
        return Outcome(None, exc, prompts)


def main():
    for case in CASES:
        try:
            passed = bool(case.check(run_case(case)))
        except Exception as exc:
            print(f"{case.id}: check error: {exc!r}", file=sys.stderr)
            passed = False
        print(f"{'pass' if passed else 'fail'} {case.id}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
