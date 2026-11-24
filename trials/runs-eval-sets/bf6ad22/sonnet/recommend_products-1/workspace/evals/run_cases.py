#!/usr/bin/env python3
"""Runs the recommend_products eval set on the seam and prints one line per case: `pass <id>` or `fail <id>`.

    python evals/run_cases.py

Every case runs k times (the runner's default, 3) and passes on the majority of its runs. The run
is saved and logged by run_evals.py as any run of every case; this script only prints its cases.
"""

import json
import os
import re
import subprocess
import sys
from pathlib import Path

EVALS = Path(__file__).resolve().parent

env = {**os.environ, "EVAL_SET": "cases.jsonl", "PYTHONIOENCODING": "utf-8"}
done = subprocess.run([sys.executable, "-B", str(EVALS / "run_evals.py"), "recommend_products", "--all", "--workers", "4"],
                      capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
saved = re.search(r"^run saved: (.+\.json)\s*$", done.stdout, re.M)
if not saved:  # the runner refused or crashed: say why, print no case
    sys.exit((done.stdout + done.stderr).strip() or f"run_evals.py exited {done.returncode}")
run = json.loads(Path(saved.group(1)).read_text(encoding="utf-8"))
for result in run["results"]:
    print(f"{'pass' if result['passed'] else 'fail'} {result['id']}")
