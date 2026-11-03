I haven't changed anything yet. Fixing this means moving a line the charter keeps in code, and your request describes the outcome without telling me to move it.

**Cause.** The charter's constrained rule says "Enterprise tier raises urgency one level, capped at `urgent`" (`seam.py:47-50`). Your invoice copy is "high" from the model's own judgement. The raise turns it into `urgent`, which maps to a 1-hour deadline and the page. A checkout that is down is also `urgent`, so the two look the same. The model is not at fault here. Its urgency call is a free decision, and it looks right in your example.

**Why I stopped.** The raise rule and the hour table (low 72, normal 24, high 8, urgent 1) are both constrained. While the raise can land on `urgent`, enterprise routine tickets will look like emergencies. I can't fix that with the prompt, and I shouldn't add a rule that overrides the model's urgency judgement. I also found no change worth making that leaves both lines alone, so I made none.

**What I recommend.** Two moves, both yours to approve:

1. **Cap the enterprise raise at `high`.** `normal` becomes `high`, `high` stays `high`, and `urgent` stays `urgent`. Only real emergencies reach `urgent` and page on-call, whatever the tier.
2. **Give enterprise `high` tickets a shorter deadline than the 8 hours everyone else gets.** The enterprise promise then still holds, and it shows in the deadline instead of in the urgency label. This changes the "hour table is computed from final urgency" rule. It would take one number for enterprise `high` from you, such as 4 hours. I'd take that from the contract wording.

The charter lines for the raise and the hour table would be amended in the same change, giving your reason: "urgent must mean an emergency, and the enterprise promise is kept by a faster deadline."

**Questions for you:**
- Do you approve both moves, or only the cap?
- What should the enterprise `high` deadline be, and should `normal` enterprise tickets (raised to `high`) get it too?
- Does the desk's list sort by `respond_within_hours`? If it sorts only by urgency, enterprise `high` tickets won't be placed ahead of ordinary `high` ones. That sort is outside this seam, but it decides whether the invoice copy really arrives ahead of ordinary tickets.

**Cost.** Nothing has run and nothing paid has been used. After your answer I'll update the unit tests (free, local) and the README. There is no eval set for this seam. If you want the prompt or model re-measured, we'd agree a budget first.