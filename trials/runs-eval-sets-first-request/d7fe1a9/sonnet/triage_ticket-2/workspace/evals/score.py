#!/usr/bin/env python3
"""Run a seam's whole eval set and print its score, from 0 to 1, as the last line.

    python evals/score.py [seam] [run_evals.py options]      (seam defaults to triage_ticket)

run_evals.py stops after the core set when the core misses the target; this wrapper passes
--target 0 so that every case always runs and the score is the share of all cases that pass.
The target (eval.md) is compared here, on the line before the score.
"""

import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
args = sys.argv[1:]
seam = args.pop(0) if args and not args[0].startswith("-") else "triage_ticket"

env = {**os.environ, "EVAL_SET": "cases.jsonl", "PYTHONIOENCODING": "utf-8"}
proc = subprocess.run([sys.executable, "-I", str(HERE / "run_evals.py"), seam, "--target", "0", *args],
                      env=env, capture_output=True, text=True, encoding="utf-8")
out = proc.stdout + proc.stderr
found = re.search(r"extended set: ([01](?:\.\d+)?) ", out)
if proc.returncode != 0 or not found:
    print(out)
    print("run failed: no score")
    sys.exit(1)

print(out.rstrip())
score = float(found.group(1))
target = re.search(r"(?m)^- Target:\s*([01](?:\.\d+)?)", (HERE / seam / "eval.md").read_text(encoding="utf-8"))
if target:
    print(f"target {float(target.group(1)):.2f}: {'met' if score >= float(target.group(1)) else 'not met'}")
print(f"{score:.2f}")
