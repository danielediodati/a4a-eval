The eval set files are written, but nothing has been run. This session denies every Bash command that needs approval, so I could not copy the runner, run the command, run the breaks, or spend any of the $2.

**What's in `evals/action_items/`**
- **`cases.jsonl`**: 28 cases, 7 per free line, one `core` case per line. Each case calls `seam.extract_action_items` and checks one thing with a deterministic check, so there is no model judge to calibrate.
  - `ai-item-*`: what counts as an action item (decisions, opinions and done things must not appear).
  - `ai-word-*`: wording is an imperative sentence.
  - `ai-owner-*`: the owner as the notes give it, including outside-attendee, several-owner and no-owner cases. The check reads the model's raw answer, because the seam drops owners who were not in the meeting.
  - `ai-due-*`: the deadline read in context, with meeting date 2026-03-03.
- **`system.py`**: runs the seam on `claude-haiku-5-5` through `claude -p --tools "" --output-format json`, and keeps the raw answer.
- **`grader.py`**: the deterministic checks.
- **`breaks.jsonl`**: an instruction break and a context break for each free line. The context breaks cut the notes, or the meeting date for the deadline line.
- **`eval.md`**: four proposed bars at 0.80, each with a reason. They are not yet confirmed by you, so the first run should wait for your OK.
- **`command.txt`**: `EVAL_SET=cases.jsonl python evals/run_evals.py action_items --all --cases`

**What's not done**
- **Runner not copied.** The command needs `evals/run_evals.py`, which lives in the eval skill's `scripts/` folder. Copy it with `cp` into `evals/`, then run `python evals/run_evals.py --agree-budget 2.00 --note "action_items eval"`.
- **Not run.** I have not run the checks, the set, or the breaks. The `claude` flags (`--tools ""`, the JSON cost field) are unverified. Please run `--check` first; it is free.
- **Output format.** The runner prints `known` for cases that do not pass on every run. You asked for `pass` or `fail` only, so either accept `known` or map it in the command.
- **Charter constraints** belong to the project's own tests, not this set: owner dropped when not an attendee, due date on or after the meeting, the 120-character cut, the cap of 10, dedupe, sorting, the header and malformed-line skips, and one model call with no retry.