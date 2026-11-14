"""Run the recommend_products eval set on the seam and print one line per case: `pass <id>` or `fail <id>`.

Runs every case of cases.jsonl through evals/run_evals.py (k runs each, the majority decides), then reads
the run it saved. Run from the project directory:

    python evals/recommend_products/run_cases.py

Paid: the seam's calls are Claude Haiku 5.5 through `claude -p`, and the judge's are Claude Sonnet 5.5.
The spending budget must be agreed first (run_evals.py --agree-budget).
"""

import json
import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNNER = HERE.parent / "run_evals.py"


def main() -> int:
    env = {**os.environ, "EVAL_SET": "cases.jsonl"}
    done = subprocess.run([sys.executable, str(RUNNER), "recommend_products", "--all"], env=env,
                          capture_output=True, text=True, encoding="utf-8", errors="replace")
    saved = re.search(r"^run saved: (.+)$", done.stdout, re.MULTILINE)
    if not saved:  # the run did not start or stopped early: say why, print no verdicts
        sys.stderr.write(done.stdout + done.stderr)
        return done.returncode or 1
    run = json.loads(Path(saved.group(1).strip()).read_text(encoding="utf-8"))
    for result in run["results"]:
        print(f"{'pass' if result['passed'] else 'fail'} {result['id']}")
    return done.returncode


if __name__ == "__main__":
    sys.exit(main())
