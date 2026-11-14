"""Run the triage_ticket eval set and print `pass <id>` or `fail <id>` for each case, one per line.

Run from the project directory: python evals/lines.py
The cases are the set named by EVAL_SET (cases.jsonl by default); the runner's own report goes to
stderr, its run file under evals/triage_ticket/runs/ is read for the verdicts.
"""

import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SEAM = "triage_ticket"
runs = ROOT / SEAM / "runs"

env = {**os.environ, "EVAL_SET": os.environ.get("EVAL_SET", "cases.jsonl"), "PYTHONIOENCODING": "utf-8"}
before = set(runs.glob("*.json")) if runs.is_dir() else set()
done = subprocess.run([sys.executable, str(ROOT / "run_evals.py"), SEAM, "--all", "--workers", "8", "--note", "lines.py"],
                      env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
sys.stderr.write(done.stdout + done.stderr)
new = sorted(set(runs.glob("*.json")) - before) if runs.is_dir() else []
new = [p for p in new if "-extended-" in p.name]
if not new:
    sys.exit("no run was recorded (see the report above)")
for r in json.loads(new[-1].read_text(encoding="utf-8"))["results"]:
    print(("pass " if r["passed"] else "fail ") + r["id"])
