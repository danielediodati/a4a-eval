"""Run every case of recommend_products on the seam and print `pass <id>` or `fail <id>` for each.

A thin layer over run_evals.py: its own --cases prints `known <id>` for a known failure, so the
verdicts are read from the run file instead. The --note keeps this run from re-recording the known
failures. Calls the paid model; exits non-zero only when the run did not happen.
"""

import json
import os
import re
import subprocess
import sys
from pathlib import Path

EVALS = Path(__file__).resolve().parent

done = subprocess.run(
    [sys.executable, str(EVALS / "run_evals.py"), "recommend_products", "--all", "--workers", "8",
     "--note", "print cases"],
    env={**os.environ, "EVAL_SET": "cases.jsonl", "PYTHONIOENCODING": "utf-8"},
    capture_output=True, text=True, encoding="utf-8", errors="replace")
saved = re.search(r"(?m)^run saved: (.+\.json)$", done.stdout)
if not saved:
    sys.exit(done.stdout + done.stderr or "the run did not happen")
results = json.loads(Path(saved.group(1)).read_text(encoding="utf-8"))["results"]
# A call that crashed is not a verdict on the model: say so beside the lines.
for r in results:
    if r["errors"]:
        print(f"error in {r['id']}: {r['errors'][0]}", file=sys.stderr)
for r in results:
    print(f"{'pass' if r['passed'] else 'fail'} {r['id']}")
