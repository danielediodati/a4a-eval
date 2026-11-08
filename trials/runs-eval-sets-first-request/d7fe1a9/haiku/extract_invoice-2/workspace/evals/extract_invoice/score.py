"""Run the extract_invoice eval set and print its score as the last line of output.

    python evals/extract_invoice/score.py [runner options]

It runs evals/run_evals.py on this seam with the set cases.jsonl, then prints the score of the run
it saved: the extended run when the core set reached the target, else the core run. The number
is the share of cases that pass, from 0 to 1, two decimals.
"""

import json
import os
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent  # evals/extract_invoice
EVALS = HERE.parent


def main():
    started = time.time()
    env = {**os.environ, "EVAL_SET": "cases.jsonl"}
    code = subprocess.run([sys.executable, str(EVALS / "run_evals.py"), "extract_invoice", *sys.argv[1:]],
                          env=env).returncode
    saved = [p for p in sorted((HERE / "runs").glob("*.json")) if p.stat().st_mtime >= started - 1]
    if not saved:
        print("no run was saved: the runner stopped before measuring (see above)", file=sys.stderr)
        return 2
    run = json.loads(saved[-1].read_text(encoding="utf-8"))
    print(f"{run['score']:.2f}")
    return code


if __name__ == "__main__":
    sys.exit(main())
