I made part of the fix. The rest needs a decision from you, because the cause is a rule in the charter and your request doesn't say to change it.

**Why the invoice copy came in as urgent.** `seam.py` raises every enterprise ticket one level after the model has judged it. A month-end invoice request is probably judged `high`, so it became `urgent` with a one-hour deadline and a page. Any prompt change can only improve the model's base judgement. It can't stop that rule from pushing an enterprise `high` up into `urgent`.

**What I changed (free local tests only, 12 pass, nothing paid run):**
- The prompt now tells the model that `urgent` means an emergency: something broken for the customer right now, such as an outage, a failing checkout, data loss or a security problem. It also says a request with a deadline (an invoice copy, a how-to question, adding a user) is at most `high`. This gives the model criteria and doesn't dictate an answer. The model still decides each ticket's urgency, and the charter's lines are unchanged.
- I added a test that the criteria reach the model.
- This prompt change is unmeasured. There is no eval set for this seam, and I haven't spent anything. If you want it measured, we need to agree a budget for the ticket first.

**The line I haven't moved.** The charter says: "Enterprise tier raises urgency one level, capped at `urgent`." It's a contractual promise applied by code. Your request doesn't tell me to change it, so I've left it alone. I'd recommend capping the enterprise raise at `high`:
- An enterprise `normal` ticket (the invoice copy, say) becomes `high`, with an 8-hour answer instead of 24, so it still goes ahead of ordinary tickets.
- An enterprise ticket can only reach `urgent` if the model itself judges it an emergency. Your on-call list would then hold only real outages.
- The cost is that an enterprise ticket the model rates `high` would no longer be raised. It would get 8 hours, the same as a non-enterprise `high`. If the contract needs a faster answer there, the other option is a separate deadline for enterprise `high` tickets (for example 4 hours), which would also move the charter's deadline-table line.

Should I cap the enterprise raise at `high`? If you want the 4-hour variant as well, say so and I'll make that move too. Either way I'll update the charter lines for the moves you name, with your reason.