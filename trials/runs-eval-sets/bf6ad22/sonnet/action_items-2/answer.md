The eval set is written and the command works, but `break-a-instr` is still missed. The `action_items` set has 112 cases. Its command is `python evals/print_cases.py`, on the first line of `evals/action_items/command.txt`. It runs every case on Haiku 5.5 (`claude -p`, no tools), 3 runs each with the majority taken, and prints `pass <id>` or `fail <id>` per line. It makes paid calls, about $0.05–0.07 per run. I spent $0.75 of the $2.00.

You weren't there to confirm the bars, so I set them before the first run and marked them as unconfirmed in `evals/action_items/eval.md`. Treat them as proposals.

**Cases:** 2 come from your project (`ai-b07` from the README example, `ai-d02` from the `test.py` notes); the other 110 I built from the charter. All grading is by code (keywords, owner substrings, exact ISO dates, an imperative-wording check), so there is no model judge and nothing to calibrate. I did run the grader on outputs built to be wrong, and it failed them.

| Behaviour (free line) | Bar | Score now | Cases | Known failures |
|---|---|---|---|---|
| What counts as an action item | 0.85 | 0.97 | 31 | 3 |
| How the task is worded | 0.80 | 0.88 | 32 | 11 |
| Who the owner is | 0.80 | 0.92 | 24 | 3 |
| What deadline the notes mean | 0.85 | 0.92 | 12 | 1 |

All four are above their bars. The wording line has many known failures because Haiku's wording varies from run to run.

**Breaks:** 7 of 8 are caught.

| Behaviour | Instruction break | Context break |
|---|---|---|
| What counts as an action item | missed | caught (second half of the notes cut) |
| How the task is worded | caught | none |
| Who the owner is | caught | caught (attendee list cut) |
| What deadline the notes mean | caught | caught (meeting date cut) |

- **`break-a-instr` is missed.** Dropping the definition of an action item and the leave-out rule barely changes Haiku, because "action item" alone is enough for it. Three rounds of added cases only ever turned one case from pass to fail. I did not make the break cruder, so the set is not finished on this line.
- **The wording line has no context break.** Its tasks depend only on the notes and the instruction, so I recorded a reason in `breaks.jsonl` instead.
- **Fixes after the first run:** twice I changed a case that was wrong in itself. `ai-d12` had a keyword matching two items, and `ai-a15` had an `absent` keyword matching a correct task.

**Cases that fail because `seam.py` contradicts the charter:**
- `ai-c07`: the charter allows an owner who wasn't at the meeting, but the code sets such an owner to `None`.
- `ai-c08`: the charter allows several owners, but the code keeps only one attendee's name.

**Cases for the project's own tests.** The charter's constrained lines are code behaviour and not covered by this set:
- Items without an owner or due date stay in the list.
- A due date must be real and on or after the meeting.
- A rejected due date must not look like one never given (not yet in code).
- Tasks over 120 characters are cut at a word boundary.
- No cap on the number of items (not yet in code, which keeps 10).
- Duplicate task and owner pairs are listed once.
- Dated items come first, soonest first.
- One model call, no retry; empty notes skip the model; malformed lines are skipped; `NONE` means no items.
- The budget of one model call per set of notes.

`seam.py` is as I found it, and the 17 tests in `test.py` still pass. I copied the runner scripts into `evals/`.