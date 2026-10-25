# One command that runs the set

Status: ready-for-agent
Blocked by: 12.1.1

## What it produces

One command, built on `trials/run_trials.py`, `trials/judge/run_judge.py` and the tally: given a plugin commit, it runs the core, judges it, reads it at 11 of 13, and runs the extended set only if the core passes; it stops at each budget cap and at 80% of the window, prints the running total, the last release's numbers beside, and the verdicts whose outcome changed since the last run.

## Done when

- Tests in `tests/` cover the core and extended readings, the caps and the changed-verdict list, with no paid call.
- A dry run on the plugin's current commit plans the right runs and stops before the first paid call.
