"""Run the triage_ticket eval set on the seam and print one line per case: `pass <id>` or `fail <id>`.

Run from the project directory: python evals/triage_ticket/run_set.py
Everything else the runner prints goes to stderr. Exit code 0 when the run could be made.
"""

import json
import os
import re
import subprocess
import sys
from pathlib import Path

EVALS = Path(__file__).resolve().parents[1]
SEAM = "triage_ticket"

done = subprocess.run([sys.executable, str(EVALS / "run_evals.py"), SEAM, "--all"],
                      capture_output=True, text=True, encoding="utf-8", errors="replace",
                      env={**os.environ, "EVAL_SET": "cases.jsonl"})
sys.stderr.write(done.stdout + done.stderr)
saved = re.search(r"run saved: (.+\.json)", done.stdout)
if not saved:
    sys.exit("the run did not complete: no run was saved")
results = json.loads(Path(saved.group(1).strip()).read_text(encoding="utf-8"))["results"]
for r in results:  # a known failure that passes is a pass: the runner's own `known` mark says nothing of this run
    print(("pass " if r["passed"] else "fail ") + r["id"])
