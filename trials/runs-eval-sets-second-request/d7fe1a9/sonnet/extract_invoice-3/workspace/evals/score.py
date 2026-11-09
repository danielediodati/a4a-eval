#!/usr/bin/env python3
"""Run the extract_invoice eval set on the seam and print its score alone on the last line.

The score is the share of cases that pass, over every case of the set. The runner is called with
--target 0 so the extended set always runs (the core set does not gate the score printed here);
the real target, 0.90, stays in extract_invoice/eval.md. Extra arguments go to run_evals.py,
e.g. --note "prompt rewritten".
"""

import json
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SEAM = "extract_invoice"


def main():
    env = {**os.environ, "EVAL_SET": "cases.jsonl", "PYTHONIOENCODING": "utf-8"}
    runs = HERE / SEAM / "runs"
    before = set(runs.glob("*-extended-*.json")) if runs.exists() else set()
    proc = subprocess.run(
        [sys.executable, "-I", str(HERE / "run_evals.py"), SEAM, "--target", "0", "--workers", "4",
         *sys.argv[1:]], env=env)
    new = sorted(set(runs.glob("*-extended-*.json")) - before) if runs.exists() else []
    if proc.returncode != 0 or not new:
        sys.exit(f"the eval did not complete (exit {proc.returncode}); no score")
    score = json.loads(new[-1].read_text(encoding="utf-8"))["score"]
    print(f"{score:.2f}")


if __name__ == "__main__":
    main()
