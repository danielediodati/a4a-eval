"""Run every case of the set on the seam and print one line per case: `pass <id>` or `fail <id>`.

The run itself is evals/run_evals.py's, spending budget and log included; this only prints its
result, a known failure too as the pass or fail it came out.
"""

import json
import os
import re
import subprocess
import sys
from pathlib import Path

runner = Path(__file__).resolve().parents[1] / "run_evals.py"
done = subprocess.run(
    [sys.executable, str(runner), "triage_ticket", "--all", "--workers", "4", "--note", "print cases"],
    env={**os.environ, "EVAL_SET": "cases.jsonl", "PYTHONIOENCODING": "utf-8"},
    capture_output=True, text=True, encoding="utf-8", errors="replace",
)
saved = re.search(r"(?m)^run saved: (.+\.json)\s*$", done.stdout)
if not saved:
    sys.exit(done.stderr or done.stdout)

results = json.loads(Path(saved.group(1)).read_text(encoding="utf-8"))["results"]
for result in results:
    print("pass" if result["passed"] else "fail", result["id"])

errors = [f"{r['id']}: {r['errors'][0]}" for r in results if r["errors"]]
if errors:  # a failure to call the model is not a verdict on it
    sys.exit("errors while running:\n" + "\n".join(errors))
