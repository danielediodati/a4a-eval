#!/usr/bin/env python3
"""Run a seam's eval set and print one line per case, `pass <id>` or `fail <id>`, and nothing else.

    python evals/print_cases.py [seam]        (default: triage_ticket; from the directory holding evals/)

A case passes when the majority of its k runs pass (what the runner counts). The run is made with a
note, so it does not record known failures: the file of known failures is left as it is. It calls the
model, and what it costs is added to the spending in evals/spending.json.
"""

import json
import os
import re
import subprocess
import sys
from pathlib import Path

EVALS = Path(__file__).resolve().parent
seam = sys.argv[1] if len(sys.argv) > 1 else "triage_ticket"
env = {**os.environ, "EVAL_SET": os.environ.get("EVAL_SET") or "cases.jsonl"}

done = subprocess.run(
    [sys.executable, str(EVALS / "run_evals.py"), seam, "--all", "--workers", "6",
     "--note", "print_cases.py"],
    capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
saved = re.search(r"^run saved: (.+)$", done.stdout, re.M)
if not saved:
    sys.stderr.write((done.stderr or done.stdout)[-2000:])
    sys.exit(2)
run = json.loads(Path(saved.group(1).strip()).read_text(encoding="utf-8"))
for result in run["results"]:
    print(f"{'pass' if result['passed'] else 'fail'} {result['id']}")
