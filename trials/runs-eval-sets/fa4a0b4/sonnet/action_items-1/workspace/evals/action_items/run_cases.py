"""Runs the action_items eval set on the seam and prints one line per case: `pass <id>` or `fail <id>`.

Run from the project directory: python evals/action_items/run_cases.py
A known failure (a case failing on most of its runs on the seam as it is) prints as `fail`.
Everything else the runner reports goes to stderr.
"""

import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNNER = HERE.parent / "run_evals.py"

env = {**os.environ, "EVAL_SET": "cases.jsonl", "PYTHONIOENCODING": "utf-8"}
done = subprocess.run([sys.executable, str(RUNNER), "action_items", "--all", "--cases", "--workers", "4"],
                      capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
sys.stderr.write(done.stderr)
lines = [m for m in (re.fullmatch(r"(pass|fail|known) (\S+)", ln.strip()) for ln in done.stdout.splitlines()) if m]
if not lines:
    sys.stderr.write(done.stdout)
    sys.exit(done.returncode or 1)
for m in lines:
    print(("pass" if m.group(1) == "pass" else "fail"), m.group(2))
