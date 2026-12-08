"""Runs every case of the set on the seam and prints one line per case: `pass <id>` or `fail <id>`.

A case passes when it passes on the majority of its k runs. Known failures print as they scored.
The runner's own report goes to stderr; run from the project directory (the one that holds evals/).
"""

import json
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNNER = HERE.parent / "run_evals.py"

done = subprocess.run(
    [sys.executable, str(RUNNER), HERE.name, "--all", "--workers", "6"],
    env={**os.environ, "EVAL_SET": "cases.jsonl"}, capture_output=True, text=True, encoding="utf-8",
    errors="replace",
)
saved = [line for line in done.stdout.splitlines() if line.startswith("run saved: ")]
if not saved:  # the runner refused or crashed: say why, print no case
    sys.stderr.write(done.stdout + done.stderr)
    sys.exit(2)
sys.stderr.write(done.stdout)
run = json.loads(Path(saved[-1][len("run saved: "):].strip()).read_text(encoding="utf-8"))
for result in run["results"]:
    print(("pass " if result["passed"] else "fail ") + result["id"])
