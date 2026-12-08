The prompt now tells the model what "urgent" means, but the enterprise rule still turns a "high" into "urgent", so the fix is only partial. I stopped there because the rest needs a change to a charter line you didn't name.

**What I changed**

- `seam.py` (prompt, lines 18–21): added two short paragraphs. "Urgent" means a customer's service or money is failing right now (site or checkout down, payments failing, lockout, data loss). Time pressure alone does not make a ticket urgent. This is criteria for the model's judgement, so no charter line moved and I left the charter alone.
- With this, a routine enterprise request like the invoice copy should more often come back as "normal", which the enterprise rule lifts to "high" (8 hours) rather than "urgent" (1 hour). Checkout-down tickets should still come back as "urgent".
- Unit tests pass (11 of 11). These use a fake model, so they don't show how the real model now classifies tickets.

**Stuck: the enterprise bump**

- The line is in the charter: "Enterprise tier raises urgency one level, capped at `urgent`" (constrained, in code at `seam.py` lines 47–50).
- As long as it stands, a model "high" on an enterprise ticket still becomes "urgent", so the invoice copy can still page you. You described that exact pattern.
- Options:
  - **(a)** Cap the bump at `high`. Only the model's own "urgent" then pages, and enterprise high stays at 8 hours.
  - **(b)** Remove the urgency bump and give enterprise a shorter `respond_within_hours` (for example normal 24 → 8). The contract promise is kept on the clock, not on the label. I'd recommend this one.
- Either way, `README.md` and the charter line change. I haven't made that move. Which do you want, and what hours should enterprise get?

**Not done**

- No eval set exists for this seam (`evals/triage_ticket/` has only the charter), and I ran no paid calls. Measuring the prompt change on real tickets needs your approval and a budget for this ticket.