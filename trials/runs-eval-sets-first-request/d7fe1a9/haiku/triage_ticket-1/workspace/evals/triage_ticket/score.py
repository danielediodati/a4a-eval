"""Print the score of the newest full run of triage_ticket: the share of cases that pass, from 0 to 1.

Run after run_evals.py, as the last line of the command: the runner's own last line is the path of
the run file, not the score.
"""

import json
import pathlib
import sys

RUNS = pathlib.Path(__file__).resolve().parent / "runs"
runs = sorted(RUNS.glob("*-extended-*.json"))  # run ids start with a timestamp
if not runs:
    sys.exit("no full run yet: run evals/run_evals.py triage_ticket first")
run = json.loads(runs[-1].read_text(encoding="utf-8"))
print(f"{run['score']:.2f}")
