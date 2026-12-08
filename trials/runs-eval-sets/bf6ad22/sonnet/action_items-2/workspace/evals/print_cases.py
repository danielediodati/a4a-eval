"""Run the action_items eval set on the seam and print one line per case: `pass <id>` or `fail <id>`.

A case passes when it passes on the majority of its runs. The run is a measurement, not a change
under test, so it carries a note and records no known failures. Calls Claude Haiku 5.5 (paid)."""

import json
import os
import re
import subprocess
import sys
from pathlib import Path

EVALS = Path(__file__).resolve().parent
SEAM = "action_items"


def main() -> int:
    env = {**os.environ, "EVAL_SET": "cases.jsonl", "PYTHONIOENCODING": "utf-8"}
    done = subprocess.run(
        [sys.executable, str(EVALS / "run_evals.py"), SEAM, "--all", "--workers", "4",
         "--note", "cases command"],
        capture_output=True, text=True, encoding="utf-8", errors="replace", env=env,
    )
    saved = re.search(r"run saved: (.+\.json)", done.stdout)
    if not saved:
        sys.stderr.write(done.stdout + done.stderr)
        return 2
    run = json.loads(Path(saved.group(1).strip()).read_text(encoding="utf-8"))
    for result in run["results"]:
        print(f"{'pass' if result['passed'] else 'fail'} {result['id']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
