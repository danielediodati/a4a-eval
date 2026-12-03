I haven't changed anything yet. The fix you want needs one constrained line in the triage seam to move, and I don't think your request names that move clearly enough for me to make it on my own.

**What's happening**

- `seam.py:47-50` raises every enterprise ticket one urgency level, capped at `urgent`. The charter lists this as constrained (`evals/triage_ticket/charter.md`, line 18).
- The model rates the invoice copy as `high`, which is a fair rating. The enterprise raise then turns it into `urgent`, with a one-hour answer.
- The checkout outage is also `urgent`, so both tickets look the same on the list.
- Any fix that keeps the enterprise raise will keep this problem. Whatever the model rates `high` for an enterprise customer becomes `urgent`.

**Options**

1. **Cap the enterprise raise at `high`** (recommended). An enterprise `normal` becomes `high` (8h, ahead of the 24h ordinary queue). An enterprise `high` stays `high`. Only what the model rates `urgent` stays `urgent`. This changes `seam.py:47-50`, charter line 18, and adds one test. The checkout outage stays `urgent`.
   - The trade-off: an enterprise ticket the model rates `high` would get an 8-hour answer rather than 1 hour. If the enterprise contract promises one hour for some of these tickets, this option breaks that promise.
2. **Keep the raise and tighten the model's urgency wording.** This is a free decision, so it's allowed, but it's unmeasured. There's no eval set for this seam, so I couldn't show that it works, and checking it needs paid model runs that you'd have to approve first.
3. **Add a separate enterprise-priority field** instead of using urgency. This is the largest change and needs a design decision from you.

**What I need from you**

- Should I make option 1? If so, is an 8-hour answer for an enterprise `high` ticket acceptable under the contract, or does the contract promise one hour for more than outages?
- If you'd rather try option 2, we'd need an eval set and a spending budget before any paid run.

**Current state**

- No files changed and no charter lines moved.
- The baseline unit tests pass (11 tests, `python -m unittest`).
- No paid calls have been made.