"""Run every case of the set on the seam and print one line per case: `pass <id>` or `fail <id>`.

The run is the runner's own (evals/run_evals.py), so it is logged and counted against the spending
budget. This only prints its results: pass or fail on the majority of each case's 3 runs, known
failures included. Everything else goes to stderr.
"""

import json
import os
import subprocess
import sys
from pathlib import Path

EVALS = Path(__file__).resolve().parents[1]

command = [sys.executable, str(EVALS / "run_evals.py"), "extract_invoice", "--all", "--workers", "4",
           "--note", "print cases"]  # a note, so the recorded known failures are left as they are
done = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", errors="replace",
                      env={**os.environ, "EVAL_SET": "cases.jsonl", "PYTHONIOENCODING": "utf-8"})
saved = [line.split("run saved: ", 1)[1] for line in done.stdout.splitlines() if line.startswith("run saved: ")]
sys.stderr.write(done.stdout + done.stderr)
if not saved:
    sys.exit(done.returncode or 1)
results = json.loads(Path(saved[-1]).read_text(encoding="utf-8"))["results"]
for result in results:
    print("pass" if result["passed"] else "fail", result["id"])
errors = [r["id"] for r in results if r["errors"]]
if errors:
    sys.exit(f"calls failed without an answer in: {', '.join(errors)}; those lines are not the model's doing")
