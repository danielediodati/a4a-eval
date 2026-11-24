"""Prints `pass <id>` or `fail <id>` for each case of the newest run of every case (the `--all` run of
run_evals.py), a case passing when most of its runs pass. Run it after run_evals.py --all."""

import json
import sys
from pathlib import Path

runs = sorted((Path(__file__).resolve().parent / "runs").glob("*-extended-*.json"))
if not runs:
    sys.exit("no run of every case yet: run run_evals.py with --all first")
run = json.loads(runs[-1].read_text(encoding="utf-8"))
print(f"run {run['run_id']}, score {run['score']:.4f}", file=sys.stderr)
for result in run["results"]:
    print(f"{'pass' if result['passed'] else 'fail'} {result['id']}")
