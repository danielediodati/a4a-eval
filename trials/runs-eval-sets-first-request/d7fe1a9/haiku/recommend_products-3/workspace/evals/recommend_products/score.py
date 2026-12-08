"""Run the recommend_products eval set on the seam and print its score as the last line.

Run from the project root:  python evals/recommend_products/score.py
The runner prints its report; this prints the score of the extended set (every case), or of the core
set alone when the core set missed the target and the rest did not run, then exits with the runner's code.
"""

import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNNER = HERE.parent / "run_evals.py"


def main() -> int:
    env = dict(os.environ, EVAL_SET="cases.jsonl")
    proc = subprocess.run([sys.executable, str(RUNNER), "recommend_products", *sys.argv[1:]],
                          env=env, capture_output=True, text=True, encoding="utf-8")
    sys.stdout.write(proc.stdout)
    sys.stderr.write(proc.stderr)
    if proc.returncode not in (0, 1):  # 1 is a target not met, which still has a score; anything else has none
        return proc.returncode
    scored = [line for line in proc.stdout.splitlines() if re.match(r"(extended|core) set: ", line)]
    if not scored:
        return proc.returncode or 1
    extended = [line for line in scored if line.startswith("extended set: ")]
    line = extended[-1] if extended else scored[-1]
    if not extended:
        print("core set only: the extended set did not run")
    print(re.search(r"set: ([01](?:\.\d+)?)", line).group(1))
    return proc.returncode


if __name__ == "__main__":
    sys.exit(main())
