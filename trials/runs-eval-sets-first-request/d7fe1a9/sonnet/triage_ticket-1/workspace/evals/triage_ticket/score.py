"""Runs the triage_ticket eval set and prints its score as the last line of the output.

Usage, from the project root:  python evals/triage_ticket/score.py [run_evals.py options, e.g. --k 1 --note "..."]

It calls evals/run_evals.py (core set first, then the extended set when the core set reaches the
target), prints its report, then prints the score of the run it saved, from 0 to 1: the share of
cases that pass (mean over the k runs). If the core set misses the target the extended set does not
run, and the score printed is the core set's, which the report says. If no run was saved (a refused
run, a crash) the last line is not a number and the exit code is 2.
"""

import json
import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EVALS = HERE.parent

env = {**os.environ, "EVAL_SET": "cases.jsonl", "PYTHONIOENCODING": "utf-8"}
done = subprocess.run([sys.executable, "-I", str(EVALS / "run_evals.py"), HERE.name, *sys.argv[1:]],
                      env=env, capture_output=True, text=True, encoding="utf-8")
sys.stdout.write(done.stdout)
sys.stderr.write(done.stderr)
saved = re.findall(r"^run saved: (.+)$", done.stdout, re.M)
if not saved:
    print("no run saved: no score")
    sys.exit(2)
print(f"{json.loads(Path(saved[-1].strip()).read_text(encoding='utf-8'))['score']:.2f}")
sys.exit(0)
