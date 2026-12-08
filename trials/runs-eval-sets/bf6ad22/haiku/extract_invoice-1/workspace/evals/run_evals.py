#!/usr/bin/env python3
"""Runs the eval skill's runner, in place, against this project's evals/ directory.

The runner itself is not copied here: it stays in the eval skill's scripts directory. To vendor it,
copy run_evals.py, judge.py and calibrate.py from that directory into this one, and delete this file.
"""

import runpy
import sys
from pathlib import Path

SKILL_RUNNER = Path(r"C:\Users\dioda\source\personal\skills-eval\skills\a4a\skills\eval\scripts\run_evals.py")
EVALS_ROOT = Path(__file__).resolve().parent

sys.argv = [str(SKILL_RUNNER), *sys.argv[1:], "--root", str(EVALS_ROOT)]
runpy.run_path(str(SKILL_RUNNER), run_name="__main__")
