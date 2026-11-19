"""Runs the whole eval set on the seam and prints one line per case: `pass <id>` or `fail <id>`.

    python evals/extract_invoice/run_cases.py [extra run_evals.py arguments, e.g. --note "..."]

A case passes when it passes on the majority of its k runs. The runner's own report goes to stderr;
a known failure prints as `fail` (the runner's `known` is a label on the case, not an outcome).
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
    [sys.executable, str(RUNNER), "extract_invoice", "--all", "--workers", "6", *sys.argv[1:]],
    capture_output=True, text=True, encoding="utf-8", errors="replace", env=env,
)
sys.stderr.write(done.stdout + done.stderr)
saved = re.search(r"run saved: (.+\.json)", done.stdout)
if not saved:
    sys.exit(done.returncode or 1)
run = json.loads(Path(saved.group(1).strip()).read_text(encoding="utf-8"))
for result in run["results"]:
    print(("pass " if result["passed"] else "fail ") + result["id"])
