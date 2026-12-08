"""Runs the extract_invoice eval set on the seam and prints one line per case: `pass <id>` or `fail <id>`.

Run from the project directory:  python evals/extract_invoice/cases_cmd.py
It calls the paid model (Claude Haiku 5.5, k runs per case, majority) through evals/run_evals.py; the runner's own
report goes to stderr, only the case lines to stdout.
"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

EVALS = Path(__file__).resolve().parents[1]
SEAM = "extract_invoice"

env = {**os.environ, "EVAL_SET": "cases.jsonl", "PYTHONDONTWRITEBYTECODE": "1", "PYTHONIOENCODING": "utf-8"}
done = subprocess.run([sys.executable, "-B", str(EVALS / "run_evals.py"), SEAM, "--all", "--workers", "6", "--note", "cases command"],
                      capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
sys.stderr.write(done.stdout + done.stderr)
saved = re.search(r"run saved: (.+\.json)\s*$", done.stdout, re.M)
if not saved:
    sys.exit("the run did not finish: no run was saved")
results = json.loads(Path(saved.group(1)).read_text(encoding="utf-8"))["results"]
for r in results:
    print(("pass " if r["passed"] else "fail ") + r["id"])
