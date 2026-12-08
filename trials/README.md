# Trials

The scripts that run the charter trials and judge them, with their briefs, protocols and results.

## Running them on this machine

- `run_trials.py`, `write_charters.py`, `judge/run_judge.py`, `run_regression.py`, `run_eval_sets.py` and `score_eval_sets.py` launch `claude -p`, and run without a refusal.
- `run_regression.py`, `run_eval_sets.py` and `score_eval_sets.py` run with `CHARTER_TRIAL_WORK=C:/a4a-trials`: the default work directory is under the home folder, so `~/.claude/CLAUDE.md` would reach every session, and the command refuses it.
- `python` is the Microsoft Store stub. Tests and scripts run with `uv run --no-project python`, e.g. `uv run --no-project python -m unittest discover -s tests`.
- Deleting a tracked file was refused once; `git rm` went through.
- A `bash` heredoc that holds Python with apostrophes or backslashes has failed to parse more than once: write the script to a file and run the file.
