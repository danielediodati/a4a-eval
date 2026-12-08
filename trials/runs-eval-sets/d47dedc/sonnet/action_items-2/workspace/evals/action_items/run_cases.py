"""Run the action_items eval set on the seam and print one line per case: `pass <id>` or `fail <id>`.

Run from the project directory:  python evals/action_items/run_cases.py
It calls evals/run_evals.py --all (so the run is logged and counted against the spending budget), then reads
the run it saved. A case passes when it passes on the majority of its k runs. Anything else (the runner's
report, errors) goes to stderr.
"""

import json
import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EVALS = HERE.parent
SEAM = HERE.name
SET = "cases.jsonl"

env = {**os.environ, "EVAL_SET": SET, "PYTHONIOENCODING": "utf-8"}
done = subprocess.run(
    [sys.executable, str(EVALS / "run_evals.py"), SEAM, "--all", "--workers", "4", *sys.argv[1:]],
    capture_output=True, text=True, encoding="utf-8", errors="replace", env=env,
)
sys.stderr.write(done.stdout + done.stderr)
saved = re.search(r"run saved: (.+\.json)", done.stdout)
if not saved:  # refused or crashed before a run was saved
    sys.exit(2)
run = json.loads(Path(saved.group(1).strip()).read_text(encoding="utf-8"))
by_id = {r["id"]: r for r in run["results"]}
for line in (EVALS / SEAM / SET).read_text(encoding="utf-8").splitlines():
    if line.strip():
        case_id = json.loads(line)["id"]
        print(("pass " if by_id[case_id]["passed"] else "fail ") + case_id)
