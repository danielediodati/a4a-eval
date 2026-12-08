# triage_ticket eval

Bars are PROPOSED, not yet confirmed by the user: the user was not available to confirm them before the first run.

- Bar: 0.90 | Which queue the ticket goes to: reading what the customer needs is why the model is here. | a ticket in the wrong queue reaches the wrong desk and waits for a second hand-off
- Bar: 0.80 | How urgent it is: the prompt does not define the levels, so the judgement is the model's; criteria, if wanted, go in the prompt, not in code. | urgency is a judgement with borderline tickets, so a case accepts both levels where two are defensible
- Bar: 0.80 | What the summary says. | the summary is the agents' first read; the cases check that the key facts are named, not the wording
- Good: a queue and an urgency the desk would pick itself; a summary that names what the customer needs
- Cases come from: the examples in test.py, then inputs built from the charter; the body-only and misleading-subject cases test reading the body, not the subject
