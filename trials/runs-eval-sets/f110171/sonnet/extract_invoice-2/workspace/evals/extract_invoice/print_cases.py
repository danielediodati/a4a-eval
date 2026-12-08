"""Run every case of the eval set on the seam and print `pass <id>` or `fail <id>` for each.

A wrapper on evals/run_evals.py, which does the running. The runner's own --cases prints `known <id>`
for a known failure; here every case is `pass` or `fail`, on the majority of its runs. The run passes a
--note, so it does not re-record the known failures. It is paid and counts against the budget in
evals/spending.json.
"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

EVALS = Path(__file__).resolve().parents[1]

done = subprocess.run(
    [sys.executable, "-X", "utf8", str(EVALS / "run_evals.py"), "extract_invoice",
     "--all", "--workers", "8", "--note", "case lines"],
    capture_output=True, text=True, encoding="utf-8", errors="replace",
    env={**os.environ, "EVAL_SET": "cases.jsonl"})
saved = re.search(r"(?m)^run saved: (.+\.json)$", done.stdout)
if not saved:  # refused or crashed before a run was saved: say why
    sys.exit(done.stderr.strip() or done.stdout.strip() or f"run_evals.py exited {done.returncode}")
results = json.loads(Path(saved.group(1)).read_text(encoding="utf-8"))["results"]
for result in results:
    print("pass" if result["passed"] else "fail", result["id"])
errors = [r["id"] for r in results if r["errors"]]
if errors:
    print(f"errors while running (see {saved.group(1)}): {', '.join(errors)}", file=sys.stderr)
