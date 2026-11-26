"""Run every case on the seam and print one line per case: `pass <id>` or `fail <id>`.

Uses the runner's own case execution (k=3, majority), without its log, bars or spending budget.
"""

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

here = Path(__file__).resolve().parent
lines = (here / "cases.jsonl").read_text(encoding="utf-8").splitlines()
cases = [json.loads(line) for line in lines if line.strip()]

with tempfile.TemporaryDirectory() as tmp:
    ids, out = Path(tmp) / "ids.json", Path(tmp) / "out.json"
    ids.write_text(json.dumps([c["id"] for c in cases]), encoding="utf-8")
    subprocess.run([sys.executable, "-B", str(here.parent / "run_evals.py"), here.name,
                    "--only", str(ids), "--out", str(out), "--workers", "6"],
                   env={**os.environ, "EVAL_SET": "cases.jsonl"}, stdout=sys.stderr, check=True)
    results = json.loads(out.read_text(encoding="utf-8"))

for r in results:
    print("pass" if r["passed"] else "fail", r["id"])
for r in results:
    if r["errors"]:
        print(f"{r['id']}: {r['errors'][0]}", file=sys.stderr)
