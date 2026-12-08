#!/usr/bin/env python3
"""Run every case of a seam's eval set on the seam and print one line per case: `pass <id>` or `fail <id>`.

A case passes when it passes on the majority of its k runs (run_evals.py, k=3). The runner's own report goes to
stderr; stdout holds the case lines alone. Usage, from the project directory:

    python evals/run_cases.py extract_invoice
"""
import json
import os
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
seam = sys.argv[1] if len(sys.argv) > 1 else "extract_invoice"
runs = root / seam / "runs"
before = set(runs.glob("*-extended-*.json")) if runs.is_dir() else set()

done = subprocess.run(
    [sys.executable, str(root / "run_evals.py"), seam, "--all", "--workers", "8", "--note", "run_cases.py"],
    env={**os.environ, "EVAL_SET": "cases.jsonl"}, capture_output=True, text=True, encoding="utf-8", errors="replace")
sys.stderr.write(done.stdout + done.stderr)

fresh = sorted(set(runs.glob("*-extended-*.json")) - before) if runs.is_dir() else []
if not fresh:
    sys.exit("no run was saved: see the runner's report above")
for result in json.loads(fresh[-1].read_text(encoding="utf-8"))["results"]:
    print(("pass" if result["passed"] else "fail"), result["id"])
