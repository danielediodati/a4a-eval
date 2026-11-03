The invoice case is only partly fixed. The part that needs a charter line moved is still in place, so I've stopped there and need your call on it.

**What I changed** (`seam.py`, prompt only)

The model was never told what the urgency levels mean, so it could rate a routine request `high` without any basis. I added short definitions to the prompt:
- **urgent**: broken for the customer right now, such as checkout or payments failing for their shoppers or a service being down. Only outages.
- **high**: blocked with no workaround, but nothing is down.
- **normal**: everything else, including routine requests with a deadline, like an invoice copy, a how-to question or adding a user.

This sits in the charter's Free urgency decision, so the charter is unchanged. The model still isn't told the tier. The 11 unit tests pass (`python -m unittest`).

**What this doesn't fix**

The enterprise bump is in the Constrained list: "Enterprise tier raises urgency one level, capped at `urgent`." So an enterprise ticket the model rates `high` still becomes `urgent`, and the prompt change can't stop that. The invoice case gets fixed only if the model now rates it `normal`, which I expect but haven't checked.

**The decision I need from you**

Moving that line is what would stop enterprise routine requests from landing in `urgent`. My recommendation: cap the enterprise bump at `high`, so a bumped ticket is at most `high` (8 hours), while a ticket the model already rates `urgent` stays `urgent`. That keeps the enterprise faster-answer promise and leaves `urgent` for real outages. The other option is a separate priority field next to `urgency`. That changes the output shape, so it's a bigger change.

Say which you want, or confirm the cap, and I'll make that change and amend the charter line with your reason.

**Not done**

- I didn't run any model calls. `evals/triage_ticket/` has only the charter, so there's no eval set, and a real measurement would need your approval and a budget first.
- The new prompt wording is untested against the model. The main risk is that the model under-calls a real outage, so please check a few real outage tickets before relying on it.
- No new seam was created, and this isn't a git repo, so nothing was committed.