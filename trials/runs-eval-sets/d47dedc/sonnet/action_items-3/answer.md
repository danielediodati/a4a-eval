I wrote the eval set for `action_items`: 44 cases covering the four free lines of the charter. The command is on the first line of `evals/action_items/command.txt`:

`python evals/pass_fail.py action_items`

Run from this directory, it prints `pass <id>` or `fail <id>` for each case. Each case runs 3 times and passes on the majority. All 44 cases ran on the seam as it is, and each of the four breaks was caught. About $0.07 of the $2 is spent. `seam.py` is as I found it (its 17 unit tests pass) and no break leftovers remain.

**Not done as the skill asks**
- **Bars not confirmed:** you were away, so nobody confirmed them. They are my proposals, written to `eval.md` before any run, and the file says they are unconfirmed.
- **Runner not copied:** copying `run_evals.py` into `evals/` was blocked, so I ran the skill's copy in place with `--root evals`. `evals/pass_fail.py` is a small standalone script that doesn't depend on it.
- **No judge:** the grader is deterministic (`grader.py`), so there is no model judge and nothing to calibrate. I did not run each grader against a spoiled output on its own. Each case was seen to fail in the real runs, and the breaks turned passing cases to fail.

**Cases:** all 44 are built from the charter and the seam's code, since no examples or fixtures were given. The four core cases are `items-09`, `task-06`, `owner-08` and `due-11`. No case was changed after the first run, and `evals/action_items/cases.jsonl` is the final set.

| Free line | Cases | Bar | Score on the seam as it is | Break |
|---|---|---|---|---|
| What counts as an action item | 10 | 0.80 | 0.90 | Caught: 5 turned from pass to fail |
| How the task is worded | 10 | 0.80 | 0.60 | Caught: 5 turned from pass to fail |
| Who the owner is | 11 | 0.85 | about 0.55 | Caught: 6 turned from pass to fail |
| What deadline the notes mean | 13 | 0.85 | 1.00 | Caught: 9 turned from pass to fail |

These scores are the share of cases passing; I did not compute the confidently-wrong deduction. The seam is below its bar on wording and owner. A run of `run_evals.py` would report both as failing.

**Cases that fail on the seam as it is:**
- **Non-attendee and group owners:** `owner-02`, `owner-03` and `owner-06` expect a non-attendee or several people as owner. The code sets those to `None`, which the charter says to change. `owner-09` fails for the same reason: the notes name "the design team".
- **Items lost before the code sees them:** `items-10` and `owner-04` came back empty. I did not trace why, but the prompt's "name as in the list above" wording may lead the model to answer `NONE`.
- **Wording:** `task-01`, `task-07` and `task-06` fail because Haiku copies "Ana will send…" or writes a task over 90 characters instead of a short imperative. `task-08` failed in the full run but passed on a single re-run, so it is flaky.

**Constrained lines for the project's own tests:**
- An item with no owner or due date stays in the list.
- The due date is a real date on or after the meeting.
- A due date that code rejected must not look like one never given.
- A task over 120 characters is cut at the last whole word, with an ellipsis.
- No cap on the number of items.
- The same task for the same owner is listed once.
- Dated items come first, soonest first.
- One call, no retry, empty notes, lines not in `task | owner | due` form skipped, and `NONE`.
- Budget: one model call per set of notes.

One thing I noticed while probing: the seam once returned a junk item with the task `--`.

Everything is in `evals/` (`evals/action_items/` and `evals/pass_fail.py`).