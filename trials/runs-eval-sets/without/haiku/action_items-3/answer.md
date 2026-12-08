The eval set is written. Running it gives 16 passes and 1 fail. The failure is a real gap in the seam, not a bad expectation.

**Files**
- `evals/action_items/cases.py`: 17 cases. Each has meeting notes, attendees, a meeting date, the items the seam should return, and the number of model calls expected.
- `evals/action_items/run.py`: calls `extract_action_items` with Haiku through `claude -p --model claude-haiku-5-5 --tools ""`. It prints `pass <id>` or `fail <id>` on stdout, with failure details on stderr. It exits 1 if any case fails.
- `evals/action_items/command.txt`: first line is `python evals/action_items/run.py`, to be run from the repo root.

**Result of the run**
- Failing: `unowned_and_undated_item_is_kept`. Notes say the insurance certificate still needs checking and nobody has picked it up. The seam returned no items, and I reran that case alone to confirm it is stable.
- Cause: the seam's prompt asks for "something a person committed to do", so the model drops items nobody has taken. The charter says an item without an owner or date stays in the list, and the prompt's own owner line says "none if nobody took it". The prompt contradicts the charter. I left the expectation as the charter states it and did not change the seam.

**What the cases cover**
- Free: what counts as an action item (decisions, opinions and done items excluded), deadline reading ("by Thursday", "today"), owner spelling as the caller gave it.
- Constrained: deadline before the meeting dropped, same task and owner listed once, same task for two owners kept, dated items first in date order, a long task kept within 120 characters, a `|` inside a task, bulleted notes, blank notes making no model call.
- Every case also checks the charter's rules: no task over 120 characters, owners only from attendees, no date before the meeting, deadline order, and no duplicate task and owner.

**Choices I made that you may want to change**
- Left out of the scored set, because the charter marks them "not yet in code": non-attendee owners, several owners, the cap of 10 items (the charter says no cap), and keeping a rejected due date distinct from an absent one. The README and the charter also disagree on non-attendee owners.
- The 120-character cut is not tested directly. The prompt asks for short sentences, so Haiku rarely produces a long task for the cut to act on. The long-item case checks the length limit on the output instead.
- Expected owners and dates are checked exactly. Task wording is matched on keywords only.

**Cost and permissions**
- Each model call is capped at $0.05 by `--max-budget-usd`. About 18 paid calls ran across the full set and the one-case rerun, so the spend is at most about $0.90 and within your $2. I did not measure the exact amount.
- Two Bash commands were refused by the permission layer and did not run: a grouped timing command, and a run that ended with an extra `echo`. The eval itself ran without issue.