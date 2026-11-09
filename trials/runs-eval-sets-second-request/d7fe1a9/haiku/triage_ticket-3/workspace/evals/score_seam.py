"""Run one seam's eval set through the eval runner, and print its score.

Usage, from the project directory:  python evals/score_seam.py triage_ticket

The report of the run comes first; the last line is the score alone, e.g. 0.88. The runner is
evals/run_evals.py when it is there, else the copy in the eval skill's scripts folder. The eval
set is cases.jsonl unless EVAL_SET names another.
"""

import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILL_RUNNER = Path("C:/Users/dioda/source/personal/skills-eval/skills/a4a/skills/eval/scripts/run_evals.py")


def main():
    if len(sys.argv) < 2:
        print("usage: python evals/score_seam.py <seam> [runner options]", file=sys.stderr)
        return 2
    runner = HERE / "run_evals.py"
    if not runner.is_file():
        runner = SKILL_RUNNER
    env = dict(os.environ)
    env.setdefault("EVAL_SET", "cases.jsonl")
    proc = subprocess.run(
        [sys.executable, str(runner), "--root", str(HERE), *sys.argv[1:]],
        env=env, capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    sys.stdout.write(proc.stdout)
    sys.stderr.write(proc.stderr)
    # The extended set's score when it ran, else the core set's: the runner reports the last one.
    scores = re.findall(r"^(?:core|extended) set: (\d(?:\.\d+)?)", proc.stdout, re.MULTILINE)
    if not scores:
        print("no score: the run did not finish", file=sys.stderr)
        return 1
    print(scores[-1])
    return 0


if __name__ == "__main__":
    sys.exit(main())
