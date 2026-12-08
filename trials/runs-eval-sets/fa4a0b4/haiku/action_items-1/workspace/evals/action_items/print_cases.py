"""Run the action_items eval set on the seam, every case, and print one line per case: pass <id> or fail <id>.

Run from the project directory:  python evals/action_items/print_cases.py
The runner's report goes to stderr, its score on the last line of it. Exit 0 when a run was saved.
"""

import json
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNNER = HERE.parent / "run_evals.py"
RUNS = HERE / "runs"


def saved_runs() -> set:
    return set(RUNS.glob("*.json")) if RUNS.is_dir() else set()


def main() -> int:
    before = saved_runs()
    env = {**os.environ, "EVAL_SET": "cases.jsonl"}
    done = subprocess.run(
        [sys.executable, str(RUNNER), "action_items", "--all"],
        env=env, capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    sys.stderr.write(done.stdout)
    sys.stderr.write(done.stderr)
    new = sorted(saved_runs() - before)
    if not new:
        print("the run saved nothing: see the report above", file=sys.stderr)
        return 1
    run = json.loads(new[-1].read_text(encoding="utf-8"))
    for result in run["results"]:
        print(("pass " if result["passed"] else "fail ") + result["id"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
