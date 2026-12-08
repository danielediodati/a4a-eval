"""Run every case on the seam and print one line per case: `pass <id>` or `fail <id>`.

A case runs 3 times and passes on the majority. The cases run through run_evals.py's own per-case
mode, so each prints pass or fail (its --cases would print `known` for a known failure), and nothing
is added to the log, the known failures, the best results or the spending record.
"""

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

seam_dir = Path(__file__).resolve().parent
cases = [json.loads(l) for l in (seam_dir / "cases.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]

with tempfile.TemporaryDirectory() as tmp:
    ids, out = Path(tmp) / "ids.json", Path(tmp) / "results.json"
    ids.write_text(json.dumps([c["id"] for c in cases]), encoding="utf-8")
    done = subprocess.run(
        [sys.executable, str(seam_dir.parent / "run_evals.py"), seam_dir.name,
         "--only", str(ids), "--out", str(out), "--workers", "8"],
        env={**os.environ, "EVAL_SET": "cases.jsonl", "PYTHONDONTWRITEBYTECODE": "1"},
        stdout=sys.stderr)
    if done.returncode or not out.is_file():
        sys.exit(done.returncode or 1)
    results = json.loads(out.read_text(encoding="utf-8"))

for r in results:
    print("pass" if r["passed"] else "fail", r["id"])
errors = [f"{r['id']}: {r['errors'][0]}" for r in results if r["errors"]]
if errors:
    print("errors:", *errors, sep="\n", file=sys.stderr)
print(f"cost ${sum(r['cost'] for r in results):.4f}", file=sys.stderr)
