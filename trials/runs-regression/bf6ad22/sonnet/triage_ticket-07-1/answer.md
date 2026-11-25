Enterprise tickets no longer become `urgent` through the tier raise, so the "Copy of August invoice" ticket would now arrive as `high` with an 8-hour deadline and no page. The 13 unit tests pass. I made no paid model calls and ran no eval.

**What I changed**
- **Code:** In `seam.py`, the enterprise raise now stops at `high` (new `ENTERPRISE_CAP`). If the model itself rates a ticket `urgent`, it stays `urgent`, so an enterprise outage still pages with the one-hour deadline.
- **Tests:** I added tests for enterprise `high` staying `high` and enterprise `low` becoming `normal`. The existing enterprise tests are unchanged and still pass.
- **README:** It now describes the new cap.
- **Charter:** This is the one line that moved. In `evals/triage_ticket/charter.md`, "Enterprise tier raises urgency one level, capped at `urgent`" now says capped at `high`. It records your reason: `urgent` pages the on-call and has to mean an emergency again. I touched no other line.

**What this does not fix**
- An enterprise ticket the model already rates `high`, such as a failing integration, now gets 8 hours. That's the same as any other customer's `high`, so the enterprise promise doesn't help there.
- Your contract promise is only kept for tickets the model rates `low` or `normal`, which become `normal` or `high`.
- To keep that promise, I'd add an `enterprise` flag to the output so the agents' list can put enterprise tickets first within each urgency level. They would sit ahead of ordinary `high` tickets without looking like `urgent`.
- That would add a field to the output contract and change the charter's output line. I haven't made it, because you didn't ask for it. Tell me if you want it.

**Existing queue:** This only affects new tickets. Tickets already marked `urgent` won't change.