"""Runs the recommend_products eval set on the seam and prints `pass <id>` or `fail <id>` per case.

Usage, from the project directory: python evals/run_cases.py
A case passes when most of its runs do. The runner's own report goes to stderr; stdout holds
the case lines alone.
"""

import json
import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SEAM = "recommend_products"

env = {**os.environ, "EVAL_SET": "cases.jsonl", "PYTHONIOENCODING": "utf-8"}
done = subprocess.run(
    [sys.executable, str(HERE / "run_evals.py"), SEAM, "--all", "--workers", "4"],
    capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
sys.stderr.write(done.stdout + done.stderr)

saved = re.search(r"run saved: (.+\.json)", done.stdout)
if not saved:
    sys.exit("the runner saved no run: see its report above")
# A run that fails a bar still saves its results: the lines are the cases', not the verdict.
for r in json.loads(Path(saved.group(1).strip()).read_text(encoding="utf-8"))["results"]:
    print(("pass " if r["passed"] else "fail ") + r["id"])
