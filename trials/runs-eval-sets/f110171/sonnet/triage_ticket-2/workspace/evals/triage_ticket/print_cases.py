"""Run every case on the seam and print one line per case: `pass <id>` or `fail <id>`.

A thin wrapper on evals/run_evals.py. The runner's own --cases prints `known <id>` for a known
failure, so the lines here come from the saved run: each case on the majority of its runs. The
runner's report goes to stderr. The run is noted, so it does not re-record the known failures.
"""

import json
import os
import re
import subprocess
import sys
from pathlib import Path

seam_dir = Path(__file__).resolve().parent
done = subprocess.run(
    [sys.executable, str(seam_dir.parent / "run_evals.py"), seam_dir.name, "--all", "--workers", "6",
     "--note", "print_cases"],
    env={**os.environ, "EVAL_SET": "cases.jsonl", "PYTHONIOENCODING": "utf-8"},
    capture_output=True, text=True, encoding="utf-8", errors="replace",
)
sys.stderr.write(done.stdout + done.stderr)
saved = re.search(r"(?m)^run saved: (.+\.json)\s*$", done.stdout)
if not saved:
    sys.exit("the eval did not run: see the report above")
results = json.loads(Path(saved.group(1)).read_text(encoding="utf-8"))["results"]
for r in results:
    print("pass" if r["passed"] else "fail", r["id"])
# A call that failed is not an answer of the seam: say so with the exit code.
if any(e.startswith(("system:", "grader:")) for r in results for e in r["errors"]):
    sys.exit("some runs crashed: see the run file")
