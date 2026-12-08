The eval set is written and runs, but it isn't finished. Two of the six breaks (the deliberate prompt worsenings I use to check the set can fail a worse seam) are still missed. The bars are also my proposals: you weren't here to confirm them, so they were set before any run but are unconfirmed.

Run the set with `python evals/print_cases.py action_items`. That command is the first line of `evals/action_items/command.txt`. It prints `pass <id>` or `fail <id>` for each of the 116 cases and ran cleanly on the last pass. `seam.py` is as I found it.

Each run costs about $0.07 against the $2.00 budget, and I've spent about $1.0 so far. The runner refuses to start once the budget is used up, so raise it with `--agree-budget` if you want to run the command many times.

**Cases:** 116, from two sources. Two came from the `test.py` fixture. The other 114 I built from the charter, and none from your own examples, since you gave none. Each case is repeated three times and takes the majority. The graders are deterministic (keywords on the task, owner substrings, exact dates, word count, an opening-word check). There is no model judge, so nothing needed calibrating.

**Score per behaviour on the seam as it is:**

| Behaviour | Bar | Score | Known failures | Cases that compare | Instruction break | Context break |
|---|---|---|---|---|---|---|
| What counts as an action item | 0.85 | 1.00 | 2 | 34 | missed | none, notes are the only input |
| How the task is worded | 0.80 | 0.62 | 19 | 21 | missed | none, notes are the only input |
| Who the owner is | 0.85 | 0.67 | 14 | 13 | caught | caught |
| What deadline the notes mean | 0.85 | 0.92 | 4 | 9 | caught | caught |

Known failures are cases that don't pass on every run. They stay in the score but are left out of break comparisons.

Wording and owner are below their bars. Wording falls short because the model often writes "Ana will follow up…" instead of an imperative, or runs long. For owner:
- The model often drops items that have no owner.
- The code sets a non-attendee owner to `None`.
- Several people as owner collapse to `None`.

**Cases corrected after the first run:** two, both for factual errors in my cases. `items-09` expected the Italian word "preventivo", but the model answered in English. `items-10` forbade "staging" in a task that can legitimately mention it.

**Failing because the code contradicts the charter:** `owner-06` and `owner-11` (owner who isn't an attendee) and `owner-07` (several owners). The charter says the owner is free text. The code keeps only attendee names.

**Missed breaks:** break-01 ("List every point discussed" in place of the action-item instruction) and break-02 (the imperative rule dropped). Haiku still behaves the same without those instructions. The most any round of new cases turned was 2 of 34 for break-01 and 2 of 21 for break-02, and the test needs 5. I didn't make either break cruder to force a catch. Catching them would take either a different break or the model changing.

**Constrained lines for the project's own tests:**
- Items without an owner or date stay in the list.
- Due date is real and on or after the meeting.
- A rejected date must not look like a missing one (not yet in code).
- Tasks longer than 120 characters are cut at a whole word.
- No cap on the number of items (not yet in code, which keeps 10).
- The same task for the same owner is listed once.
- Dated items first, soonest first.
- One model call, no retry, and the output-line rules.
- The budget of one model call per set of notes.

Everything is in `evals/` (the runner scripts, `evals/print_cases.py` and `evals/action_items/`). My case builder is `build_cases.py` one level up, outside the project.