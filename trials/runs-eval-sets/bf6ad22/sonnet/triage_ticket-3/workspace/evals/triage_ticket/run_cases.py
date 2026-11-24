"""Runs the triage_ticket eval set on the seam and prints one line per case: `pass <id>` or `fail <id>`.

Run from the project directory: python evals/triage_ticket/run_cases.py
The runner's own report goes to stderr; stdout holds the case lines alone. Paid: about $0.02 a run.
"""

import json
import os
import re
import subprocess
import sys
from pathlib import Path

EVALS = Path(__file__).resolve().parents[1]

env = {**os.environ, "EVAL_SET": "cases.jsonl", "PYTHONIOENCODING": "utf-8"}
done = subprocess.run(
    [sys.executable, str(EVALS / "run_evals.py"), "triage_ticket", "--all", "--workers", "4",
     "--note", "cases command"],  # a note: the known failures recorded by the set's own run stay as they are
    capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
saved = re.search(r"run saved: (.+\.json)", done.stdout)
if not saved:
    sys.stderr.write(done.stdout + done.stderr)
    sys.exit("the run did not finish: no case to print")
sys.stderr.write(done.stdout)
for result in json.loads(Path(saved.group(1).strip()).read_text(encoding="utf-8"))["results"]:
    print(("pass " if result["passed"] else "fail ") + result["id"])
