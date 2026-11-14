# triage_ticket eval

- Bar: 0.90 | Which queue the ticket goes to: reading what the customer needs is why the model is here. | a wrong queue sends the ticket to the wrong desk, and the cases name the need in the body, so a model that reads it should clear this
- Bar: 0.80 | How urgent it is: the prompt does not define the levels, so the judgement is the model's; criteria, if wanted, go in the prompt, not in code. | the levels are left to the model, so adjacent-level misses are expected: 0.80 allows one miss in five, and a missed urgent gets its own case
- Bar: 0.85 | What the summary says. | a summary that does not name the customer's need is of no use in the ticket list; the keyword groups are a floor, so a pass says the need is named, not that it reads well
- Good: the queue is the desk that can act on the need, not the one the subject word suggests; the urgency is the level a desk lead would give a ticket of that kind, the urgent level reserved for an outage, data loss or many users blocked; the summary names what the customer needs in one line.
- Cases come from: the test.py fixture ticket, then cases built from the charter. No traces or user complaints exist yet.
- Direction: tiers are free or pro, never enterprise, in the urgency cases, since the enterprise raise is code and not the model's; the ValueError for an empty ticket is code's and is covered by test.py.
