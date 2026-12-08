The eval set for `action_items` is written. The command in `evals/action_items/command.txt` is `python evals/print_cases.py`; run from this directory, it prints `pass <id>` or `fail <id>` for each of the 65 cases. On its last run, 62 passed and 3 failed, all three owner cases.

**You still need to confirm the bars.** You were away, so I set them myself before the first run; `eval.md` marks them as unconfirmed and gives a reason for each.

There are 65 cases: 1 from the README example, 2 from the `test.py` fixture and 62 built from the charter. The scores below are from the run that recorded the known failures (cases that didn't pass all 3 tries).

| Behaviour | Bar | Score | Known failures / cases compared | Instruction break | Context break |
|---|---|---|---|---|---|
| What counts as an action item | 0.85 | 1.00 (23/23) | 0 / 23 | caught (6 cases) | caught (14): last line of notes lost |
| How the task is worded | 0.85 | 1.00 (12/12) | 1 / 11 | caught (11) | caught (9): first line lost |
| Who the owner is | 0.85 | **0.73 (11/15), below bar** | 5 / 10 | caught (8) | caught (7): speaker labels stripped |
| What deadline the notes mean | 0.90 | 1.00 (15/15) | 0 / 15 | caught (10) | caught (10): meeting date cut |

The later run of your command scored owner 0.80, because some of these cases pass only some of the time.

**Why owner fails**
- **Code and prompt both contradict the charter.** The charter allows several owners or a non-attendee. The code turns "Ana Ruiz, Tom Becker" or an outsider into `None`, and the prompt asks for a name from the attendee list. Fixing only the code won't be enough.
- **Affected cases:** `own-pair`, `own-pair-speaker`, `own-outsider` and `own-outsider-team`. `own-pair-speaker` passed on the last run, but not reliably.
- **Also unreliable:** `own-nobody`, where the model sometimes drops the item nobody took.

**For your unit tests, not this set**
- An item without an owner or due date stays in the list.
- The due date is a real date, on or after the meeting.
- A rejected date must look different from a missing one (not in the code yet).
- Tasks over 120 characters are cut at a word, with an ellipsis.
- No cap on the number of items (the code still keeps 10, and `test.py` asserts that cap).
- The same task for the same owner is listed once.
- Dated items come first, soonest first; undated ones keep the model's order.
- One model call with no retry; empty notes make no call; malformed lines are skipped; `NONE` means no items.
- Budget: one model call per set of notes.

`test.py` also asserts that a non-attendee owner is dropped, which contradicts the charter. All 17 tests pass today.

**Choices to check**
- **Model call:** I replaced the CLI's default system prompt with "You are a helpful assistant." and ran it with no tools, from an empty directory. The test harness retries if the `claude` process crashes or can't start.
- **Grading:** everything is checked by code, with no model judge. Wording means an opening verb from a list, at most 15 words, and naming the subject. That last requirement is my reading of the README, and the wording context break depends on it.
- **Changes after seeing results:** I added missing verbs ("redo", "go" and a few others) after two correct answers were marked wrong. I also added 10 "what counts" cases, aimed at finished work and uncommitted wishes, until that instruction break was caught.
- **Not fully blind:** my cost check used the `test.py` notes, so I saw that output before writing the two fixture cases.
- **A refused command:** my first setup command was denied because its shell variables couldn't be checked. I reran the steps with literal paths.

**Cost:** about $0.68 of your $2. Each run of the command costs about $0.05, takes a few minutes and counts against that same budget. When it runs out the command will refuse to start; `python evals/run_evals.py --agree-budget <dollars> --note "<label>"` sets a new one.

`seam.py` is unchanged; the breaks were applied temporarily and restored. Everything I added is under `evals/`.