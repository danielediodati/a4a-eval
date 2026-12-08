"""Run the extract_invoice eval set and print one line per case: `pass <id>` or `fail <id>`.

A known failure (a case failing on the seam as it is) prints as `fail`. Paid: every case runs k=3 times.
"""

import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
env = {**os.environ, "EVAL_SET": "cases.jsonl", "PYTHONIOENCODING": "utf-8"}
done = subprocess.run(
    [sys.executable, str(HERE / "run_evals.py"), "extract_invoice", "--all", "--cases", "--workers", "4",
     "--note", "pass_fail command"],
    capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
found = 0
for line in done.stdout.splitlines():
    match = re.fullmatch(r"(pass|fail|known) (\S+)", line.strip())
    if match:
        print(("pass" if match.group(1) == "pass" else "fail"), match.group(2))
        found += 1
if not found:
    sys.stderr.write(done.stdout + done.stderr)
    sys.exit(1)
