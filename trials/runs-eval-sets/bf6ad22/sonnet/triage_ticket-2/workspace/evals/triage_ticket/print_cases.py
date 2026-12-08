"""Run the eval set on triage_ticket and print one line per case: `pass <id>` or `fail <id>`.

Run from the project directory: python evals/triage_ticket/print_cases.py [extra run_evals.py arguments]
The runner's own report goes to stderr; stdout holds the case lines alone.
"""

import json
import os
import re
import subprocess
import sys
from pathlib import Path

EVALS = Path(__file__).resolve().parents[1]
SEAM = "triage_ticket"

env = {**os.environ, "EVAL_SET": "cases.jsonl"}
done = subprocess.run(
    [sys.executable, str(EVALS / "run_evals.py"), SEAM, "--all", "--note", "print_cases", *sys.argv[1:]],
    capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
sys.stderr.write(done.stdout + done.stderr)
saved = re.search(r"run saved: (.+\.json)", done.stdout)
if not saved:
    sys.exit("no run was saved: see the report above")
run = json.loads(Path(saved.group(1).strip()).read_text(encoding="utf-8"))
for r in run["results"]:
    print(("pass " if r["passed"] else "fail ") + r["id"])
