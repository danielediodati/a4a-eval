The eval set is written and runs, but the seam scores 0.88 against the 0.90 target, so it does not yet meet the target.

**Files** (in `evals/action_items/`)
- `cases.json`: 24 cases. Each has notes, attendees, a meeting date, and the exact items expected. Each case is tied to a charter rule (decisions and opinions excluded, owners outside the meeting kept with `None`, dates before the meeting dropped, duplicates, ordering, truncation, blank notes).
- `run_eval.py`: calls `extract_action_items` with the real model (`claude -p --model claude-haiku-5-5 --tools ""`), checks each case, and prints one line per case. Then it prints the pass count and the cost, and the score alone on the last line.
- `command.txt`: first line is `python evals/action_items/run_eval.py`, which works from the repo root.

**Results**
- Three full runs, each 21 of 24 passed, scored 0.88.
- The failing cases change between runs (02, 12, 13 in one run; 09, 13, 18 in another). Raw answers show the cause is output format, not the reading. Haiku sometimes adds commentary, writes a line like `Tom Becker | Tom Becker | 2026-03-17`, or writes a two-field line. The seam's parser drops those lines, so the case gets zero items.
- I did not change `seam.py` or the cases to reach the target.

**Decisions I made**
- A case passes only if its item count matches exactly and every expected item matches on owner and due date.
- Each case runs one model call, matching the charter's one-call budget. The empty-notes case makes no call.
- I left out multi-owner cases because the charter says the code doesn't handle them yet.

**Spend:** under $0.05 of the $2 allowance.

**Denied commands:** two Bash calls were denied by the permission system, one using `find -exec` and one using a `time ( … )` group. I did not retry them and used the file tools and plain commands instead.

**Next step (your call):** the most direct fix is to tighten the prompt so the model writes only the lines, with no commentary, and perhaps handle two-field lines. The charter's "no retry" rule rules out a second call. I can make that change and re-run the eval if you want.