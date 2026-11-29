"""Run the eval set on the seam and print `pass <id>` or `fail <id>`, one case per line.

Runs the eval runner (which logs the run and counts its cost against evals/spending.json), then
reads the saved run: the runner's own --cases would print `known <id>` for known failures.
The runner's report goes to stderr; stdout holds the case lines alone.
"""

import json
import os
import re
import subprocess
import sys
from pathlib import Path

evals = Path(__file__).resolve().parents[1]
done = subprocess.run(
    [sys.executable, str(evals / "run_evals.py"), "triage_ticket", "--all", "--workers", "6",
     "--note", "case listing"],
    env={**os.environ, "EVAL_SET": "cases.jsonl", "PYTHONIOENCODING": "utf-8"},
    capture_output=True, text=True, encoding="utf-8", errors="replace")
sys.stderr.write(done.stdout + done.stderr)
saved = re.search(r"(?m)^run saved: (.+\.json)\s*$", done.stdout)
if not saved:
    sys.exit("the eval runner did not complete a run: see above")
results = json.loads(Path(saved.group(1)).read_text(encoding="utf-8"))["results"]
for r in results:
    print(f"{'pass' if r['passed'] else 'fail'} {r['id']}")
errors = [r["id"] for r in results if r["errors"]]
if errors:
    sys.exit(f"errors while running: {', '.join(errors)} (see the run file)")
