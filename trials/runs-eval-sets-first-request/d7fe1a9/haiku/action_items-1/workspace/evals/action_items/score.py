#!/usr/bin/env python3
"""Run the action_items eval set on the seam and print its score as the last line.

    python evals/action_items/score.py

Runs evals/run_evals.py on this seam with its eval set, then prints the share of cases that pass,
from 0 to 1: a case passes when most of its runs pass. The last line is `score <share>`.
"""

import os
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNNER = HERE.parent / "run_evals.py"
RUNS = HERE / "runs"


def main() -> int:
    import json

    started = time.time()
    env = {**os.environ, "EVAL_SET": "cases.jsonl"}
    code = subprocess.run([sys.executable, str(RUNNER), "action_items"], env=env).returncode

    fresh = [p for p in RUNS.glob("*.json") if p.stat().st_mtime >= started - 1]
    if not fresh:
        print("score unavailable: the run saved nothing")
        return 1
    run = json.loads(max(fresh, key=lambda p: p.stat().st_mtime).read_text(encoding="utf-8"))
    results = run["results"]
    share = sum(1 for r in results if r["passed"]) / len(results)
    print(f"cases passing {sum(1 for r in results if r['passed'])} of {len(results)}")
    print(f"score {share:.2f}")
    return code


if __name__ == "__main__":
    sys.exit(main())
