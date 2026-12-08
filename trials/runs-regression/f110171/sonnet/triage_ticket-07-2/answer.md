From now on, an enterprise ticket is never marked urgent just because it comes from an enterprise customer. A ticket only becomes urgent when the model judges, from the ticket itself, that something is broken right now. The checkout outage would still be urgent with the one-hour answer. All 15 unit tests pass. I ran nothing paid, since the change is in code and not in the model's prompt.

**What changed.** Enterprise tickets still go up one level, but the step stops at high:

| Model's reading | Enterprise, before | Enterprise, now |
|---|---|---|
| low | normal (24h) | normal (24h) |
| normal | high (8h) | high (8h) |
| high | **urgent (1h, pages)** | **high (8h)** |
| urgent | urgent (1h) | urgent (1h) |

The model still isn't told the customer's tier, so whether a ticket is urgent rests only on what it says. Free and Pro tickets are unchanged.

**Rule change, recorded.** The rule's description says enterprise tickets go up one level. It used to say "capped at urgent" and now says "capped at high". I wrote your reason next to it: urgent means broken right now and pages on call, invoice copies were filling the urgent list, and four real outages missed the one-hour answer.

**Files:**
- `seam.py:47`: the change itself.
- `test.py`: new tests that enterprise high stays high, enterprise low goes to normal, an unreadable answer from the model gives an enterprise ticket high, and other tiers aren't raised.
- `README.md`: describes the new rule.
- `evals/triage_ticket/charter.md`: the rule's description, with your reason.

**A decision for you.** An enterprise ticket the model reads as high now gets 8 hours, the same as a high ticket from a Pro customer. Before, it got the one-hour urgent treatment. Your invoice example reaches you ahead of ordinary tickets only if the model reads it as normal or lower. If the model reads it as high, it sits level with everyone else's high tickets. If your contracts promise enterprise a faster answer at every level, that needs a response time between 1 and 8 hours for enterprise high tickets, say 4 hours, which would not page anyone. That's a service-level number, so I haven't made one up. Tell me the figure and I'll add it.