The eval set is written and `evals/action_items/command.txt` holds `python evals/action_items/run.py`. It prints one `pass <id>` or `fail <id>` line per case, from the project directory. I used $0.13 of the $2 cap.

**What's in `evals/action_items/`**
- `cases.jsonl`: 41 single-turn cases, all built from the charter (no user examples or traces existed). Four are core: `act-01`, `wording-01`, `owner-01`, `due-01`.
- `system.py`: calls `seam.extract_action_items` with the model as `claude -p --model claude-haiku-5-5 --tools ""`.
- `grader.py`: deterministic checks only. No model judge, so no calibration was needed.
- `eval.md`: bars for the four free lines.
- `breaks.jsonl`: one break per free line.
- `run.py`: the runner. Each case runs 3 times and the majority decides. `--break all` runs the breaks.

**Scores on the seam as it is** (one run, 41 cases)

| Free line | Bar (proposed) | Score | Breaks |
|---|---|---|---|
| What counts as an action item | 0.80 | 1.00 | caught |
| How the task is worded | 0.80 | 0.57 | missed |
| Who the owner is | 0.80 | 0.75 | caught |
| What deadline the notes mean | 0.85 | 0.78 | caught |

- **Owner:** `owner-01` (several owners) and `owner-02` (non-attendee) fail because the code keeps only attendee names. The charter says so. `owner-02` also fails on the model's side, since it often writes `none`.
- **Wording:** the model often puts the owner's name first or copies the note's sentence. These are real failures.
- **Deadline:** `due-04` and `due-06` are model failures. `due-07` loses its item to a format slip.
- **`due-06` is ambiguous:** "needs the contract back … by tomorrow" doesn't clearly commit Ana to act. I left it unedited, failing. It should be reviewed.

**What you should decide**
- **Bars:** I wrote them before the first run, but you didn't confirm them, and they are proposals. Confirm or change them in `eval.md`.
- **Post-run changes:** I added cases after the first run, to give the breaks enough passing cases to test. I added `act-08`–`act-10`, `wording-07`–`wording-14` and `due-08`–`due-09`. I didn't edit any existing case.
- **break-01 was rewritten:** the original edit (dropping one "leave out decisions" sentence) changed nothing, because the prompt's first sentence already covers it. The rewrite replaces the definition of an action item with "the items discussed"; it is caught.
- **break-02 is missed:** I tried two versions. The first moved one case; the second, asking for "who does what", moved none. I stopped there rather than keep tuning it. The wording line is therefore not verified by a break.

**Deviations from the skill**
- I could not copy the skill's runner scripts into `evals/`, because the permission was denied. `run.py` is a small self-contained runner instead. It does the per-case output and the break check, but it writes no `log.md`, and there is no calibration or budget ledger.
- I could not delete `evals/action_items/.second.txt`, a stray output file from one of my runs. It is safe to remove.

**Not covered by the set:** the constrained lines (the item cap, a rejected date that should not look like "never given") go to the project's own tests. The charter says two of those are not yet in code: the cap of 10 and the date handling.