"""Run every case of the set on the seam and print `pass <id>` or `fail <id>`, one per line.

The runner does the running, within the budget in evals/spending.json. This only prints each case's
majority result: the runner's own --cases says `known` for a known failure, not pass or fail.
"""

import json
import os
import re
import subprocess
import sys
from pathlib import Path

SEAM_DIR = Path(__file__).resolve().parent

done = subprocess.run(
    [sys.executable, str(SEAM_DIR.parent / "run_evals.py"), SEAM_DIR.name, "--all", "--workers", "4",
     "--note", "case listing"],  # a note, so listing never rewrites the known failures
    env={**os.environ, "EVAL_SET": "cases.jsonl"}, capture_output=True, text=True,
    encoding="utf-8", errors="replace")
saved = re.search(r"^run saved: (.+\.json)$", done.stdout, re.MULTILINE)
if not saved:
    sys.exit(done.stderr or done.stdout)
results = json.loads(Path(saved.group(1)).read_text(encoding="utf-8"))["results"]
errors = [f"{r['id']}: {r['errors'][0]}" for r in results if r["errors"]]
if errors:
    print("\n".join(errors), file=sys.stderr)
for r in results:
    print("pass" if r["passed"] else "fail", r["id"])
