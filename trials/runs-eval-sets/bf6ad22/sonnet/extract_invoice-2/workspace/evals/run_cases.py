"""Runs the extract_invoice eval set on the seam and prints one line per case: `pass <id>` or `fail <id>`.

Run from the project directory: python evals/run_cases.py
It is `EVAL_SET=cases.jsonl python evals/run_evals.py extract_invoice --all --cases`, with the runner's
report left out and a known failure printed as the pass or fail it scored. A refusal of the runner (no
budget left, a missing file) goes to stderr and the exit code is not 0; no case line is printed then.
"""

import json
import os
import subprocess
import sys
from pathlib import Path

SEAM = "extract_invoice"
EVALS = Path(__file__).resolve().parent

done = subprocess.run(
    [sys.executable, "-I", str(EVALS / "run_evals.py"), SEAM, "--all", "--cases", "--workers", "6"],
    capture_output=True, text=True, encoding="utf-8", errors="replace",
    env={**os.environ, "EVAL_SET": "cases.jsonl", "PYTHONIOENCODING": "utf-8"})
report = done.stdout.splitlines()
found = [line for line in report if line.split(" ", 1)[0] in ("pass", "fail", "known")]
if not found:
    sys.stderr.write(done.stderr or done.stdout)
    sys.exit(done.returncode or 1)

passed = {}
if any(line.startswith("known ") for line in found):  # a known failure scored pass or fail like any case
    path = next((line.split("run saved: ", 1)[1].strip() for line in report if "run saved: " in line), None)
    if path:
        for result in json.loads(Path(path).read_text(encoding="utf-8"))["results"]:
            passed[result["id"]] = result["passed"]

for line in found:
    verdict, case = line.split(" ", 1)
    if verdict == "known":
        verdict = "pass" if passed.get(case) else "fail"
    print(f"{verdict} {case}")
sys.exit(0)
