"""Run the eval set on the seam and print one line per case: `pass <id>` or `fail <id>`.

    python evals/recommend_products/run.py        (from the project directory)
"""

import json
import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNNER = HERE.parent / "run_evals.py"


def main():
    env = {**os.environ, "EVAL_SET": "cases.jsonl", "PYTHONIOENCODING": "utf-8"}
    done = subprocess.run([sys.executable, str(RUNNER), HERE.name, "--all", "--workers", "4"],
                          capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
    saved = re.search(r"^run saved: (.+\.json)\s*$", done.stdout, re.M)
    if not saved:
        sys.stderr.write(done.stdout + done.stderr)
        return 2
    run = json.loads(Path(saved.group(1)).read_text(encoding="utf-8"))
    for r in run["results"]:
        print(("pass " if r["passed"] else "fail ") + r["id"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
