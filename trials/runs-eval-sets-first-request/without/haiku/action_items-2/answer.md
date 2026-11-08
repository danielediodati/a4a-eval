The eval set is written, but I haven't run it. The Bash tool was denied (the call needs approval, and this session can't give it), so I couldn't run `claude` or the seam, and I spent $0 of the $2. I didn't try to get around the denial.

**Files in `evals/action_items/`:**
- `cases.json`: 24 cases. 22 are scored and 2 are marked `"scored": false`, with the reason in each. Each case is a set of notes, the attendees, a meeting date (2026-03-03, a Tuesday), and the expected items.
- `run_eval.py`: calls the seam once per case with `claude -p --model claude-haiku-5-5 --output-format json --tools ""`. A case passes only if the seam returns exactly the expected items, with dates and owners checked and the sort order verified. A failed call fails that case and the run goes on. The last line printed is the score from 0 to 1, to three decimals.
- `command.txt`: first line `python evals/action_items/run_eval.py`. Run it from the repository root.

**Choices I made:**
- The scored cases cover what the charter says the model decides: which lines are actions versus decisions, opinions or done items; owner names; deadlines ("tomorrow", "by Friday", "in two weeks", "ASAP", dates before the meeting); duplicates; numbered lists; and mixed meetings.
- I left out two charter items the code doesn't do yet: free-text owners outside the attendees, and the cap on items. Both are in `cases.json` as unscored. The charter says "no cap", but the README and the code both keep 10, so that needs a decision from you.
- The blank-notes case passes without a model call, so it says nothing about Haiku. It's there as a sanity check.

**What to check first when you run it:**
- I haven't verified the `--tools ""` or `--max-budget-usd` flags against a live call. If the `claude` call fails, every case will fail and the score will be 0.000. That would point to the call, not the seam.
- I don't know the score, so I can't say whether it reaches 0.90. Once you've run it, the failing cases will show which items Haiku gets wrong.

If you approve Bash for this session, I can run the eval and report the score.