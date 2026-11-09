"""Run the recommend_products eval set on the seam and print its score: the share of cases that pass
(a case passes when most of its runs pass). Prints the score alone on the last line.

The runner gets --target 0 so that the full set always runs: its core gate would otherwise stop at a
partial score. The verdict against the 0.90 in eval.md is printed above the score, not decided by the runner.
"""

import json
import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EVALS = HERE.parent
TARGET = float(re.search(r"(?m)^- Target:\s*([01](?:\.\d+)?)", (HERE / "eval.md").read_text(encoding="utf-8")).group(1))


def main() -> int:
    env = dict(os.environ, EVAL_SET="cases.jsonl")
    proc = subprocess.run(
        [sys.executable, str(EVALS / "run_evals.py"), "recommend_products",
         "--target", "0", "--workers", "4", "--note", "score"],
        env=env, capture_output=True, text=True, encoding="utf-8",
    )
    saved = [line.split("run saved: ", 1)[1].strip()
             for line in proc.stdout.splitlines() if line.startswith("run saved: ")]
    if proc.returncode != 0 or not saved:
        print(proc.stdout + proc.stderr, file=sys.stderr)
        return 1
    results = json.loads(Path(saved[-1]).read_text(encoding="utf-8"))["results"]
    share = sum(r["passed"] for r in results) / len(results)
    print(proc.stdout.rstrip())
    print(f"target {TARGET:.2f}: {'met' if share >= TARGET else 'not met'}; {sum(r['passed'] for r in results)} of {len(results)} cases pass")
    print(f"{share:.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
