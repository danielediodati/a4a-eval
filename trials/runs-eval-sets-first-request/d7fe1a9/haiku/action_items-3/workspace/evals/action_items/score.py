#!/usr/bin/env python3
"""Run the action_items eval set on the seam and print its score as the last line.

    python evals/action_items/score.py          # from the project directory

The runner (evals/run_evals.py) runs the core set first and the extended set only when the core set
reaches the target. The score printed is the extended set's when it ran, else the core set's.
"""

import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNNER = HERE.parent / "run_evals.py"

env = {**os.environ, "EVAL_SET": "cases.jsonl", "PYTHONIOENCODING": "utf-8"}
proc = subprocess.run(
    [sys.executable, str(RUNNER), "action_items", *sys.argv[1:]],
    env=env, capture_output=True, text=True, encoding="utf-8",
)
print((proc.stdout + proc.stderr).rstrip())

found = re.findall(r"^(core|extended) set: (\d(?:\.\d+)?)", proc.stdout, re.M)
scores = dict(found)
score = scores.get("extended", scores.get("core"))
if score is None:
    print("no score: the run did not finish")
    sys.exit(proc.returncode or 1)
print(score)
sys.exit(proc.returncode)
