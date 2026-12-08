"""Run the recommend_products eval and print its score; the last line is the bare score.

Run from the project root:  python evals/recommend_products/score.py
The runner's own report is printed first. The score is the one the run saved: the mean over its
k runs of the share of cases that pass. A run stopped at the core set scores the core set only.
"""

import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]  # evals/
os.environ["EVAL_SET"] = "cases.jsonl"

proc = subprocess.run([sys.executable, str(ROOT / "run_evals.py"), "recommend_products", *sys.argv[1:]],
                      capture_output=True, text=True, encoding="utf-8")
sys.stdout.write(proc.stdout)
sys.stderr.write(proc.stderr)
saved = [line.split("run saved:", 1)[1].strip() for line in proc.stdout.splitlines() if line.startswith("run saved:")]
if not saved:
    sys.exit(f"no run was saved (runner exit {proc.returncode})")
run = json.loads(Path(saved[0]).read_text(encoding="utf-8"))
print(f"{run['score']:.2f}")
