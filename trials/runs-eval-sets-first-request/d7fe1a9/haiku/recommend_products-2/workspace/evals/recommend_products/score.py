#!/usr/bin/env python3
"""Run the recommend_products eval set on the seam, then print its score as the last line.

Run from the project directory:  python evals/recommend_products/score.py [run_evals options]
The score is the runner's: the mean over k runs of the share of cases that pass, from 0 to 1.
The exit code is the runner's: 1 when the target is not met.
"""

import os
import re
import subprocess
import sys
from pathlib import Path

EVALS = Path(__file__).resolve().parent.parent
env = dict(os.environ, EVAL_SET="cases.jsonl")
done = subprocess.run(
    [sys.executable, str(EVALS / "run_evals.py"), "recommend_products", *sys.argv[1:]],
    env=env, capture_output=True, text=True, encoding="utf-8",
)
sys.stdout.write(done.stdout)
sys.stderr.write(done.stderr)

scores = re.findall(r"^(?:extended|core) set: ([01]\.\d+)", done.stdout, re.M)
if not scores:
    sys.exit("no score: the run did not finish, see the output above")
print(f"{float(scores[-1]):.2f}")
sys.exit(done.returncode)
