"""Run the recommend_products eval set and print its score as the last line.

    python evals/recommend_products/score.py            # the full run: core set, then the rest if it reaches the target
    python evals/recommend_products/score.py --check    # free checks only, no call

The score is the runner's: the share of case runs that pass, averaged over the k runs per case.
If the core set misses the target, the extended set does not run and the score is the core set's.
"""

import json
import os
import re
import subprocess
import sys
from pathlib import Path

EVALS = Path(__file__).resolve().parents[1]  # evals/
SEAM = "recommend_products"

env = dict(os.environ)
env.setdefault("EVAL_SET", "cases.jsonl")
proc = subprocess.run(
    [sys.executable, str(EVALS / "run_evals.py"), SEAM, *sys.argv[1:]],
    env=env, capture_output=True, text=True, encoding="utf-8",
)
output = proc.stdout + proc.stderr
sys.stdout.write(output)

saved = re.search(r"run saved: (.+\.json)", output)
if saved is None or "--check" in sys.argv:
    print("score: none, no run was saved")
    sys.exit(proc.returncode or 2)

run = json.loads(Path(saved.group(1).strip()).read_text(encoding="utf-8"))
print(f"score {run['score']:.2f}")
sys.exit(proc.returncode)
