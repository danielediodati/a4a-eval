"""Runs the recommend_products eval set on the seam and prints one line per case: `pass <id>` or `fail <id>`.

Usage, from the project directory:  python evals/run_cases.py [seam]

It runs every case (the runner's --all) and reads each case's majority result from the run the
runner saves. Anything else the runner says goes to stderr.
"""

import json
import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
seam = sys.argv[1] if len(sys.argv) > 1 else "recommend_products"
done = subprocess.run(
    [sys.executable, "-I", str(HERE / "run_evals.py"), seam, "--all", "--workers", "6"],
    capture_output=True, text=True, encoding="utf-8", errors="replace",
    env={**os.environ, "EVAL_SET": os.environ.get("EVAL_SET", "cases.jsonl")})
sys.stderr.write(done.stdout + done.stderr)
saved = re.search(r"run saved: (.+\.json)\s*$", done.stdout, re.M)
if not saved:
    sys.exit(done.returncode or 1)
for r in json.loads(Path(saved.group(1)).read_text(encoding="utf-8"))["results"]:
    print(("pass " if r["passed"] else "fail ") + r["id"])
