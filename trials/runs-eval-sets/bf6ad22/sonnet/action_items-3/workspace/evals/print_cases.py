#!/usr/bin/env python3
"""Run the action_items eval set on the seam and print one line per case: `pass <id>` or `fail <id>`.

Usage, from the project directory:  python evals/print_cases.py [seam]

A case passes when it passes on the majority of its k runs (the runner's rule). The runner's own report
is in evals/log.md and the run file; stdout holds the case lines alone.
"""

import json
import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
seam = sys.argv[1] if len(sys.argv) > 1 else "action_items"
env = {**os.environ, "EVAL_SET": "cases.jsonl", "PYTHONIOENCODING": "utf-8"}
done = subprocess.run([sys.executable, str(HERE / "run_evals.py"), seam, "--all", "--workers", "4"],
                      capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
saved = re.search(r"run saved: (.+\.json)", done.stdout)
if not saved:  # refused or crashed before a run: say why, print no case
    sys.stderr.write(done.stdout + done.stderr)
    sys.exit(2)
for result in json.loads(Path(saved.group(1).strip()).read_text(encoding="utf-8"))["results"]:
    print(("pass " if result["passed"] else "fail ") + result["id"])
