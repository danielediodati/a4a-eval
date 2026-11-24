"""Run the extract_invoice eval set on the seam and print one line per case: `pass <id>` or `fail <id>`.

A case passes when most of its k runs pass. Everything else the runner prints goes to stderr.
Usage, from the project directory: python evals/extract_invoice/run_cases.py
"""

import json
import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNNER = HERE.parent / "run_evals.py"

env = {**os.environ, "EVAL_SET": "cases.jsonl", "PYTHONIOENCODING": "utf-8"}
done = subprocess.run(
    [sys.executable, str(RUNNER), "extract_invoice", "--all", "--workers", "4", "--note", "eval command"],
    capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
saved = re.search(r"^run saved: (.+\.json)\s*$", done.stdout, re.M)
if not saved:
    sys.stderr.write(done.stdout + done.stderr)
    sys.exit(done.returncode or 1)
sys.stderr.write(done.stdout)
results = json.loads(Path(saved.group(1)).read_text(encoding="utf-8"))["results"]
for r in sorted(results, key=lambda r: r["id"]):
    print(("pass " if r["passed"] else "fail ") + r["id"])
