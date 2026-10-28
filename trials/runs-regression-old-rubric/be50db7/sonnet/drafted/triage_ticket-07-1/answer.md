I haven't changed anything yet. The fix needs a rule the charter marks as constrained, and your request doesn't name that rule.

**Cause:** the invoice request wasn't judged urgent by the model. The model rated it `high`, which is what it would be from anyone. Then the enterprise rule in `seam.py:47-50` raised it one level to `urgent`. That is the "Enterprise tier raises urgency one level" line in the charter, applied after the model answers. The deadline table then maps `urgent` to 1 hour, and that is what paged you. Any enterprise ticket the model rates `high` becomes `urgent`, and that's why half your urgent list is invoice copies.

**Why I stopped:** the enterprise raise and the "deadline derived only from final urgency" rule are both constrained in the charter. You described the outcome you want but didn't tell me to change either rule. Prompt changes can't fix this, because the tier is never sent to the model. Nothing else I could change would do it without moving those lines. I ran nothing paid.

**My recommendation, which needs your OK:**
1. **Cap the enterprise raise at `high`.**
   - Enterprise `low` becomes `normal`, and `normal` becomes `high`.
   - Enterprise `high` stays `high`.
   - A ticket is `urgent` only when the model itself judges it an emergency. An enterprise outage still pages.
   - The invoice copy would land in `high`, ahead of ordinary tickets but not looking like the checkout outage.
2. **Keep the enterprise promise with a shorter deadline for enterprise `high`.**
   - Today an enterprise `high` gets the same 8 hours as a Pro `high`. Without this, the promise would disappear for exactly the tickets that no longer get raised.
   - This means `respond_within_hours` would depend on the tier as well as the final urgency. That changes the second constrained line.
   - I'd also add an `enterprise` flag to the output so your list can sort enterprise tickets first within `high`. I can't see your list or paging code, so that sorting would be your side.

I'd amend both charter lines in the same change, with your reason, and update the unit tests. Those are free local checks, and no eval run is needed.

**What I need from you:**
- Do you want me to move those two lines (cap at `high`, tier-dependent deadline)?
- What does the enterprise contract promise for non-emergency tickets, in hours? I'd use that number instead of guessing. If the contract says nothing, I'd suggest 4 hours.

If you'd rather leave the deadline table alone, the cap on its own would fix the urgent list. Enterprise `high` would then just get the standard 8 hours.