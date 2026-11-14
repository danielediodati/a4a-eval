The eval set is written, but I have not run it against Haiku. Every attempt to call `claude -p` was denied by the session's permission system, and the denial said further approval-gated actions would be denied for the rest of the session. I made no paid calls, so the spend is $0 of the $2 allowed. I also could not run a stubbed check of the cases; I only confirmed the runner compiles.

**What's in place**
- `evals/action_items/cases.json`: 19 cases. They cover the charter's free judgments (commitment vs. decision/opinion/done, wording, owner spelling, relative deadlines) and its constrained rules (unowned and undated items kept, a deadline before the meeting dropped, same task and owner listed once, dated items first, long task shortened, more than ten items, blank notes make no model call).
- `evals/action_items/run.py`: calls `claude -p --model claude-haiku-5-5 --tools ""` once per case through `extract_action_items`, checks each case, and prints `pass <id>` or `fail <id>`. Failure reasons and the returned items go to stderr. Four cases run at a time.
- `evals/action_items/command.txt`, first line: `python evals/action_items/run.py`. It must run from the project root.

**Expected failures, by design**
The charter says these are "not yet in code", so they should fail even with a perfect model until `seam.py` changes:
- `owner_outside_attendees_is_kept`: the code sets a non-attendee owner to `None`.
- `several_owners_are_kept`: the code sets a joint owner to `None`.
- `more_than_ten_items_all_kept`: the code caps the list at 10.

**Not covered**
- The charter's rule that a rejected due date must not look like one never given. That needs a change to what the seam returns, so there is no case for it yet.

**Choices I made**
- The runner always exits 0. Results are the pass/fail lines, so a failing case does not look like a crash.
- Invariants are checked on every case, not just the ones that name them: one model call per non-blank notes, no task over 120 characters, no duplicate task and owner, no due date before the meeting, dated items first and soonest first, and no task opening with a reported-speech word or an attendee's first name.

**Risks to expect on the first live run**
- Cases that depend on Haiku's wording (duplicate detection, the long-task case, relative dates) may flake.
- I confirmed `--tools ""` in `claude --help`, but not at runtime.

To get real results, run `python evals/action_items/run.py` from the project root. I'd expect the three known-gap cases to fail, plus any model flakes. Next, I'd check the actual output and tune the cases that flake.