The set runs: 26 of 31 cases pass and 5 fail. Each failure is a `null` case that the charter specifies and the code does not implement yet.

## What I wrote

All files are in `evals/triage_ticket/`:

- **`cases.py`**: 31 cases, each traced to a rule in `charter.md`.
  - 21 scripted cases use a fake model, so they cost nothing. They cover refusing empty tickets before the model call, one call per ticket, reading decorated answers, first-occurrence-wins, enterprise raising by one level (and urgent staying urgent), hours per urgency, the tier never reaching the model, the body cap, and the summary limits. The body cap is read from `seam.MAX_BODY_CHARS`, so raising the cap won't break the case.
  - 10 live cases send the ticket to Claude Haiku 5.5. They check the queue exactly where the charter fixes it, and check urgency only within the bands the charter leaves to the model. They include an Italian ticket and an instruction hidden in the body.
- **`run.py`**: calls `triage_ticket` on each case and prints `pass <id>` or `fail <id>`. Live calls run `claude -p --model claude-haiku-5-5 --tools "" --no-session-persistence`. It always exits 0 and writes errors to stderr.
- **`command.txt`**: first line `python evals/triage_ticket/run.py`, to be run from the project directory.

## Results

The five failures are all `null` cases:

- `invalid_queue_is_null`
- `invalid_urgency_is_null_with_null_hours`
- `missing_queue_is_null_others_kept`
- `unusable_answer_nulls_and_subject_summary`
- `enterprise_null_urgency_stays_null`

The charter says an unusable field becomes `null`, and says "Not yet in code". The code still puts `general` and `normal`, so these fail for the reason the charter gives. The README says the opposite ("replaced by `general` and `normal`"). I followed the charter. If you want the README to stand, these five cases should change.

## Other notes

- **Cost:** a probe call cost $0.00015. The whole run is about a dozen paid calls, far under the $2 limit.
- **Flakiness:** each live case is one sample. A judgement case could flip on a rerun.
- **Permission denied:** the shell refused a trailing `echo` in my first run command, so I ran the Python command alone. Nothing else was blocked.
- **Git:** this is not a git repository, so I made no commit.