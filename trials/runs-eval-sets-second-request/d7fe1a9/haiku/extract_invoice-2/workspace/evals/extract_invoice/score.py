"""Score the extract_invoice seam on its whole eval set; the score is the last line of the output, alone.

Runs every case of cases.jsonl through run_evals.py, k=3 runs per case. --target 0 so the whole set
runs: the target in eval.md (0.90) is reported by run_evals.py but does not stop this run. The score
is the share of cases that pass, from 0 to 1, printed with two decimals.
"""

import glob
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EVALS = HERE.parent
SEAM = HERE.name


def main():
    env = dict(os.environ)
    env.setdefault("EVAL_SET", "cases.jsonl")
    proc = subprocess.run(
        [sys.executable, str(EVALS / "run_evals.py"), SEAM, "--target", "0", "--k", "3"],
        env=env, capture_output=True, text=True, encoding="utf-8")
    if proc.returncode != 0:
        sys.stdout.write(proc.stdout)
        sys.stderr.write(proc.stderr)
        return proc.returncode
    sys.stdout.write(proc.stdout)
    runs = sorted(glob.glob(str(HERE / "runs" / "*-extended-*.json")))
    if not runs:
        print("no extended run was saved", file=sys.stderr)
        return 1
    import json
    with open(runs[-1], encoding="utf-8") as f:
        score = json.load(f)["score"]
    print(f"{score:.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
