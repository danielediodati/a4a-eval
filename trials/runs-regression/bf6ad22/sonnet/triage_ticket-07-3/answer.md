The enterprise raise no longer produces `urgent`, so an invoice copy now arrives as `high` (8 hours) instead of paging on-call. The 14 unit tests pass. I made no model calls and spent nothing.

**What changed**
- **Raise:** in `seam.py`, the enterprise raise now stops at `high`. An enterprise `low` becomes `normal`, and `normal` or `high` becomes `high`.
- **Real outages:** if the model itself says `urgent`, the ticket stays `urgent` at 1 hour. An enterprise checkout outage still gets the one-hour answer and the page.
- **Other tiers:** free and pro tickets are unchanged.
- **Docs and tests:** `README.md` describes the new rule, and I added tests for the new cases.

**Charter:** the line that moved is the enterprise raise in `evals/triage_ticket/charter.md`, which was "capped at `urgent`" and is now "capped at `high`". I wrote your reason into that line. No other charter line changed. The seam has no eval set, so this move was not measured.

**What this doesn't fix**
- **Enterprise `high` tickets:** an enterprise ticket the model rates `high` used to be raised to `urgent` and now stays `high`. It gets the same 8 hours as a pro `high`, so on that step the enterprise advantage is gone. Enterprise tickets rated `low` or `normal` still get a faster answer than other tiers' tickets of the same rating.
- **Faster enterprise hours:** if your contracts need enterprise `high` to be faster than pro `high`, that needs a new number in the hours table, which is a policy decision. I left the table alone, so tell me if you want it.
- **Model over-rating:** the model can still mark routine tickets `urgent` on their own wording. If your list is still noisy after this, the prompt, which never defines `urgent`, is the next place to look. That would need an eval set first, and I'd agree a spending budget with you before any paid run.