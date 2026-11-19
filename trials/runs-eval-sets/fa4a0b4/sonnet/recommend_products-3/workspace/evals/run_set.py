"""Runs the recommend_products eval set on the seam; prints `pass <id>` or `fail <id>` per case."""
import os
import subprocess
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
env = {**os.environ, "EVAL_SET": "cases.jsonl"}
done = subprocess.run([sys.executable, str(here / "run_evals.py"), "recommend_products", "--all", "--cases",
                       "--workers", "4"], capture_output=True, text=True, encoding="utf-8", errors="replace",
                      env=env)
lines = done.stdout.splitlines()
cases = [l.split(None, 1) for l in lines if l.split(None, 1)[:1] in (["pass"], ["fail"], ["known"])]
if not cases:
    sys.stderr.write(done.stdout + done.stderr)
    sys.exit(1)
for verdict, case_id in cases:
    print(("pass" if verdict == "pass" else "fail"), case_id)
