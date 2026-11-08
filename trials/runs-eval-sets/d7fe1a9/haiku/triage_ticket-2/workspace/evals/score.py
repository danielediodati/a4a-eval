#!/usr/bin/env python3
"""Run one seam's whole eval set and print its score: the share of cases that pass, from 0 to 1.

    python evals/score.py triage_ticket

The runner (run_evals.py) runs the set and prints its report. This wrapper runs it with --target 0,
so the extended set runs too and the score covers every case, then prints the score as the last line,
alone, with no label. The seam's target stays in evals/<seam>/eval.md; the report above says whether
the score meets it. Standard library only.
"""

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EVAL_SET = "cases.jsonl"


def main() -> int:
    seam = sys.argv[1] if len(sys.argv) > 1 else "triage_ticket"
    runs = ROOT / seam / "runs"
    before = set(runs.glob("*.json")) if runs.exists() else set()
    env = {**os.environ, "EVAL_SET": EVAL_SET}
    proc = subprocess.run([sys.executable, str(ROOT / "run_evals.py"), seam, "--target", "0", "--workers", "4"],
                          env=env)
    if proc.returncode != 0:
        print(f"the run did not finish (exit {proc.returncode}); no score", file=sys.stderr)
        return proc.returncode
    new = [p for p in runs.glob("*-extended-*.json") if p not in before]
    if not new:
        print("no extended run was written (the budget may have refused it); no score", file=sys.stderr)
        return 1
    import json
    run = json.loads(max(new, key=lambda p: p.stat().st_mtime).read_text(encoding="utf-8"))
    print(f"{run['score']:.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
