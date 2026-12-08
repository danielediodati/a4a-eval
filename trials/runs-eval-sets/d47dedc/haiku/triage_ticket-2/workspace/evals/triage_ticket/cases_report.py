"""Prints each case of the last run as `pass <id>` or `fail <id>`. Reads the runner's report on stdin
and follows its `run saved:` line to the run file."""

import json
import sys
from pathlib import Path

saved = None
for line in sys.stdin:
    if line.startswith("run saved:"):
        saved = line.split(":", 1)[1].strip()

if saved is None:
    sys.exit("no run saved: the run did not finish, so there are no cases to report")

run = json.loads(Path(saved).read_text(encoding="utf-8"))
for result in run["results"]:
    print(f"{'pass' if result['passed'] else 'fail'} {result['id']}")
