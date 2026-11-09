"""Prints the triage_ticket eval score (share of cases passing) alone on the last line."""
import os
import subprocess
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
env = {**os.environ, "EVAL_SET": "cases.jsonl"}
sys.exit(subprocess.run([sys.executable, str(here / "run_evals.py"), "triage_ticket", "--all", "--workers", "4"],
                        env=env).returncode)
