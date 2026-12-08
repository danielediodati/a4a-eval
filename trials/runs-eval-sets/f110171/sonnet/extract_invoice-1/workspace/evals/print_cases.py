#!/usr/bin/env python3
"""Run the extract_invoice eval set on the seam and print `pass <id>` or `fail <id>` per case.

The cases are run by run_evals.py, each 3 times, majority deciding. Calls the paid model (about $0.09 a run);
nothing is logged or counted against evals/spending.json, and no known failures or best results are changed.
"""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

EVALS = Path(__file__).resolve().parent
SEAM = "extract_invoice"


def main():
    if (EVALS / SEAM / ".break-in-progress.json").exists():
        sys.exit("a break check is running or was cut short, so seam.py may be broken: run run_evals.py first")
    env = {**os.environ, "EVAL_SET": "cases.jsonl", "PYTHONUTF8": "1", "PYTHONDONTWRITEBYTECODE": "1"}
    cases = (EVALS / SEAM / env["EVAL_SET"]).read_text(encoding="utf-8").splitlines()
    ids = [json.loads(line)["id"] for line in cases if line.strip()]
    with tempfile.TemporaryDirectory() as tmp:
        chosen, out = Path(tmp) / "ids.json", Path(tmp) / "results.json"
        chosen.write_text(json.dumps(ids), encoding="utf-8")
        subprocess.run([sys.executable, str(EVALS / "run_evals.py"), SEAM, "--only", str(chosen),
                        "--out", str(out), "--workers", "12"], env=env, check=True, stdout=sys.stderr)
        results = json.loads(out.read_text(encoding="utf-8"))
    for result in results:
        print(f"{'pass' if result['passed'] else 'fail'} {result['id']}")
    # A call that never answered is not the model getting it wrong: say so, apart from the case lines.
    crashed = [r for r in results if r["errors"]]
    if crashed:
        print(f"errors (not model answers) in: {', '.join(r['id'] for r in crashed)}: {crashed[0]['errors'][0]}",
              file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
