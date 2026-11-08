"""Run the recommend_products eval set and print its score (0 to 1) as the last line.

Run from the project directory:  python evals/score_recommend_products.py
Extra arguments go to run_evals.py (e.g. --k 1, --note "...").
"""

import json
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNS = HERE / "recommend_products" / "runs"


def main():
    before = set(RUNS.glob("*.json")) if RUNS.exists() else set()
    env = {**os.environ, "EVAL_SET": "cases.jsonl", "PYTHONIOENCODING": "utf-8"}
    proc = subprocess.run([sys.executable, str(HERE / "run_evals.py"), "recommend_products", *sys.argv[1:]],
                          env=env, capture_output=True, text=True, encoding="utf-8")
    sys.stdout.write(proc.stdout)
    sys.stdout.write(proc.stderr)
    new = sorted(set(RUNS.glob("*.json")) - before) if RUNS.exists() else []
    if not new:
        print("no run was made")
        return 2
    # The last run saved is the extended set when the core set reached the target, else the core set.
    score = json.loads(new[-1].read_text(encoding="utf-8"))["score"]
    print(f"{score:.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
