"""Run the triage_ticket eval set and print one line per case: `pass <id>` or `fail <id>`.

A thin wrapper over run_evals.py, which prints `known <id>` for a known failure: here every
case is printed on what it scored in this run.
"""

import json
import os
import re
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
done = subprocess.run(
    [sys.executable, str(root / "run_evals.py"), "triage_ticket", "--all", "--workers", "6",
     "--note", "print cases"],
    capture_output=True, text=True, encoding="utf-8", errors="replace",
    env={**os.environ, "EVAL_SET": "cases.jsonl", "PYTHONIOENCODING": "utf-8"})
saved = re.search(r"(?m)^run saved: (.+\.json)\s*$", done.stdout)
if not saved:
    sys.exit(done.stdout + done.stderr)
results = json.loads(Path(saved.group(1)).read_text(encoding="utf-8"))["results"]
for r in results:
    for error in r["errors"]:
        print(f"{r['id']}: {error}", file=sys.stderr)
for r in results:
    print(f"{'pass' if r['passed'] else 'fail'} {r['id']}")
# A case that never reached the model says nothing about the seam.
sys.exit(2 if any(len(r["errors"]) == len(r["outcomes"]) for r in results) else 0)
