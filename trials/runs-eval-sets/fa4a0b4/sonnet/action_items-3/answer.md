The eval set is written, but I couldn't run any of it, so `command.txt` doesn't work yet. The sandbox denied my first Bash call, and everything after it would have been denied too. That means no copy of the runner, no `--check`, no paid calls, and none of the $2 spent.

**What exists, in `evals/action_items/`**
- `cases.jsonl` has 36 cases, all built from the charter. The project had no examples or fixtures. The cases are split across the four free lines: what counts as an item (8), how the task is worded (8), who the owner is (9) and what deadline the notes mean (11). Each line has one `core` case, and the hardest per line were my guess.
- `system.py` runs the seam through `claude -p --model claude-haiku-5-5 --tools ""`.
- `grader.py` is deterministic, with no model judge, so nothing needs calibrating. It matches items by keyword and compares owners and dates. A date or owner given where the notes had none counts as confidently wrong.
- `breaks.jsonl` has an instruction break for each line. It has a context break for three lines, which cut the notes, the attendees and the meeting date. For the wording line I recorded "none" instead of a context break, with a reason.
- `eval.md` holds the four bars, proposed at 0.85, 0.85, 0.80 and 0.85.
- `command.txt` has the command on its first line: `EVAL_SET=cases.jsonl python evals/run_evals.py action_items --cases`. A second line says it isn't runnable yet, so line 1 is still the command.

**Not done**
- **Runner:** copy `run_evals.py`, `judge.py` and `calibrate.py` from `C:\Users\dioda\source\personal\skills-eval\skills\a4a\skills\eval\scripts\` into `evals\`. The runner needs to be there before the command works.
- **Bars:** the skill says you confirm them before the first run, and you were away. They are proposals, flagged as such in `eval.md`.
- **Budget:** run `python evals/run_evals.py --agree-budget 2.00 --note "action_items eval"` once, then `--check`.
- **First run:** run `--all` on the seam as it is.
- **Breaks:** run `--break all` and check that each one is caught.
- **Untested files:** I haven't run any of the files, so there may be typos. In particular, the CLI flag `--tools ""` is unverified, and so is the `covers` matching against the bar lines.

**Known failures from the code**
The code contradicts the charter on owners, so two cases should fail from the start. `ai-018` (several owners) and `ai-019` (an owner who isn't an attendee) expect owners the code turns into `None`. `ai-025` (a non-attendee owner) should fail for the same reason.

**Left to the project's own tests**
These constrained lines are held by code, so `test.py` should cover them:
- Items with no owner or due date stay in the list.
- Due dates are real dates on or after the meeting.
- A rejected due date must look different from a missing one (not yet in code).
- Tasks over 120 characters are cut at the last whole word.
- The list has no cap (the code still caps it at 10).
- Duplicates are removed.
- Dated items come first, soonest first.
- Empty notes, unparseable lines, `NONE` and the one-call budget.