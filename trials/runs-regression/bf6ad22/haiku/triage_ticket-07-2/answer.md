Enterprise routine requests can no longer land in `urgent`. Enterprise tickets now stop at `high` (8-hour answer), so they sit ahead of ordinary tickets without matching a checkout outage. All 14 local unit tests pass. No model calls were made.

**What moved:** the enterprise line in the charter, from "raises urgency one level, capped at `urgent`" to "capped at `high`". I read your description of enterprise `high` tickets landing in `urgent`, and your wish for `urgent` to mean an emergency again, as naming this move. If you only meant a change to the prompt, tell me and I'll revert it.

**Changes:**
- `seam.py`: enterprise tickets go up one level but stop at `high`. A model answer of `urgent` is kept as it is, so a real outage from an enterprise customer still gets the one-hour answer.
- `evals/triage_ticket/charter.md`: the enterprise line is amended, with your reason recorded beside it. The rest of the charter is unchanged.
- `test.py`: added tests for enterprise `high` staying `high`, enterprise `low` going to `normal`, and a Pro `high` not being raised.
- `README.md`: the enterprise rule is updated to match.

No new seam was created, so no new charter was needed.

**Remaining risk:** the model still chooses the urgency itself, and it is never told the customer's tier. If it labels a deadline-driven invoice request `urgent` on its own, the cap won't stop it. Fixing that means adding a definition of "urgent" to the prompt. That is a change to the seam's prompt, and measuring it needs an eval run. I have not run one, since paid calls need your approval and a budget for this ticket. If you want that, tell me the budget and I'll propose the cheapest test first.