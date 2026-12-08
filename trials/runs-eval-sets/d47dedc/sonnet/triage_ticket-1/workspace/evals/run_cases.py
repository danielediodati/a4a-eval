"""Run the triage_ticket eval set on the seam and print `pass <id>` or `fail <id>` per case.

Usage (from the project directory): python evals/run_cases.py
Everything else (the runner's report) goes to stderr; stdout holds only the case lines.
"""

import json
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SEAM = "triage_ticket"
SET = "cases.jsonl"

env = {**os.environ, "EVAL_SET": SET, "PYTHONDONTWRITEBYTECODE": "1", "PYTHONIOENCODING": "utf-8"}
done = subprocess.run([sys.executable, str(HERE / "run_evals.py"), SEAM, "--all", "--root", str(HERE)],
                      capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
sys.stderr.write(done.stdout + done.stderr)

runs = sorted((HERE / SEAM / "runs").glob("*-extended-*.json"))
if not runs:
    sys.exit("no run was saved")
run = json.loads(runs[-1].read_text(encoding="utf-8"))
# a case that crashed (the model call failed) is a failure; the runner's exit code is not used,
# since it is 1 whenever a behaviour is below its bar
for r in run["results"]:
    print(("pass " if r["passed"] else "fail ") + r["id"])
