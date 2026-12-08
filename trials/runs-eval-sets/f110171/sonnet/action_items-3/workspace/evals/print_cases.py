"""Run the action_items eval set on the seam and print `pass <id>` or `fail <id>` for every case.

The run goes through run_evals.py, so it is logged and counted against the agreed spending budget.
A case passes on the majority of its runs. Known failures print what they really did, not `known`.
The --note keeps this run from re-recording the known failures. The runner's report goes to stderr.
"""

import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

done = subprocess.run(
    [sys.executable, str(ROOT / "run_evals.py"), "action_items", "--all", "--workers", "3",
     "--note", "case listing"],
    env={**os.environ, "EVAL_SET": "cases.jsonl", "PYTHONIOENCODING": "utf-8"},
    capture_output=True, text=True, encoding="utf-8", errors="replace")
sys.stderr.write(done.stdout + done.stderr)

saved = re.search(r"(?m)^run saved: (.+\.json)\s*$", done.stdout)
if not saved:  # refused or crashed before a run was saved
    sys.exit(done.returncode or 1)
for result in json.loads(Path(saved.group(1)).read_text(encoding="utf-8"))["results"]:
    print("pass" if result["passed"] else "fail", result["id"])
