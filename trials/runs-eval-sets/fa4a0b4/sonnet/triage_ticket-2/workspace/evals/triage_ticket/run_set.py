"""Run the triage_ticket eval set on the seam and print one line per case: `pass <id>` or `fail <id>`.

A known failure (the runner's `known <id>`) is a failing case here. Run from the project directory:
    python evals/triage_ticket/run_set.py
"""

import os
import subprocess
import sys
from pathlib import Path

evals = Path(__file__).resolve().parent.parent
done = subprocess.run(
    [sys.executable, str(evals / "run_evals.py"), "triage_ticket", "--all", "--cases", "--workers", "4"],
    env={**os.environ, "EVAL_SET": "cases.jsonl"}, capture_output=True, text=True, encoding="utf-8",
    errors="replace",
)
for line in done.stdout.splitlines():
    word, _, case_id = line.partition(" ")
    if word in ("pass", "fail", "known") and case_id and " " not in case_id:
        print(("fail" if word == "known" else word), case_id)
if done.returncode not in (0, 1):
    sys.stderr.write(done.stderr or done.stdout)
    sys.exit(done.returncode)
