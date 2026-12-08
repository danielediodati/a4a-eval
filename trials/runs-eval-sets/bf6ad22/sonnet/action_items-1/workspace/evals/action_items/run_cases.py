"""Run the action_items eval set on the seam and print one line per case: `pass <id>` or `fail <id>`.

Run from the project directory:  python evals/action_items/run_cases.py [extra run_evals.py flags]
A case passes when the majority of its k runs pass. The full report stays in evals/action_items/runs/.
"""

import json
import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNNER = HERE.parent / "run_evals.py"

env = {**os.environ, "EVAL_SET": os.environ.get("EVAL_SET", "cases.jsonl"), "PYTHONIOENCODING": "utf-8"}
done = subprocess.run([sys.executable, str(RUNNER), "action_items", "--all", "--cases", *sys.argv[1:]],
                      capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
saved = re.search(r"run saved: (.+\.json)\s*$", done.stdout, re.M)
if not saved or not Path(saved.group(1).strip()).is_file():
    sys.stderr.write(done.stdout + done.stderr)
    sys.exit(done.returncode or 1)
run = json.loads(Path(saved.group(1).strip()).read_text(encoding="utf-8"))
for r in run["results"]:
    print(("pass " if r["passed"] else "fail ") + r["id"])
