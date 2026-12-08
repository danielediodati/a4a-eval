The eval set for `action_items` is finished: 71 cases, and all 8 breaks are caught. The seam currently misses the owner bar (0.64 against 0.85). I set the bars myself since you were away, so please confirm or change them.

**Command** (first line of `evals/action_items/command.txt`): `python evals/action_items/print_cases.py`. I ran it once: 67 `pass` and 4 `fail`, all four on owner cases. A run costs about $0.05 and neither checks nor records the $2 budget.

**Cases:** 2 inputs come from the README example and `test.py` notes, reused across several cases; I built the rest from the charter. There were no examples from you. The README example is behind 4 cases, the `test.py` notes behind 4 (one uses only its venue sentence), and the other 63 are built.

Scores are from the last full run through the runner. "Compare" means cases that passed all 3 repeats, so a later change can be measured against them. The rest are "known failures".

| Behaviour | Cases | Bar | Score | Known failures | Compare | Instruction break | Context break |
|---|---|---|---|---|---|---|---|
| What counts as an action item | 35 | 0.80 | 1.00 | 1 | 34 | caught | caught |
| Task wording | 14 | 0.85 | 1.00 | 3 | 11 | caught | caught |
| Owner | 11 | 0.85 | **0.64** | 4 | 7 | caught | caught |
| Deadline | 11 | 0.90 | 1.00 | 2 | 9 | caught | caught |

The reason for each bar is in `evals/action_items/eval.md`.

**Owner failures**
- **Code contradicts the charter:** in `owner-not-attendee` and `owner-two-people` the model named the right owners, and `seam.py` replaced them with `None`.
- **Model and code:** in `owner-external-team` the model gave no owner or no item, and the code would drop a non-attendee anyway.
- **Model, or a debatable case:** in `owner-unclear` the model answered `NONE` for a task nobody took. I expected it listed with no owner.

The other flaky cases include replies as prose or in the wrong line format, and `NONE` for a hedged commitment (`wording-rambling`).

**How the set was adjusted after seeing results**
- **Added cases:** the loosened "what counts" instruction was first missed. I added decision-only and wishful-thinking notes until it was caught, and added wording cases that line was short of. Their expected answers follow the charter, but they were aimed at the breaks, so the 1.00 on "what counts" is not an independent sample.
- **Grader fix:** the wording grader rejected valid verbs such as "fill", "talk" and "repair", so I widened its list. It is still a fixed list and could reject another good verb. It checks length, opening verb and no first person, not how good the wording is.

**Not covered by this set (for your unit tests)**
- Items without an owner or date stay in the list.
- A due date is real and on or after the meeting.
- A rejected date looks different from a missing one (not in code yet).
- Tasks over 120 characters are cut at a word, with an ellipsis.
- No cap on the number of items (the code still keeps 10).
- Duplicate task and owner pairs are listed once.
- Dated items come first, soonest first.
- One model call with no retry, no call for empty notes, malformed lines skipped, `NONE` means no items.
- Budget: one model call per set of notes.

The 17 existing tests pass, but I didn't check which of these lines they cover.

**Setup and spending**
- **Model call:** the adapter runs `claude -p --model claude-haiku-5-5` with no tools and customisations off. I replaced Claude Code's default system prompt with "You are a helpful assistant." If your product calls the model differently, change `system.py` and rerun.
- **Spending:** $1.02 recorded of your $2. On top of that are the final command run (about $0.05) and one break check that crashed before recording its cost (likely under $0.05). The crash didn't recur on rerun.
- **Blocked command:** an early shell command, including a one-off test call to the model, was denied by the permission check. I didn't rerun it; model calls went through the eval runner.
- **Your code:** `seam.py` is as you left it. Everything new is under `evals/`.