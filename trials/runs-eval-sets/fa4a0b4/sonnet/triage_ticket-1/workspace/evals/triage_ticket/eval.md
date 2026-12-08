# triage_ticket eval

- Bar: 0.85 | Which queue the ticket goes to: reading what the customer needs is why the model is here. | a ticket in the wrong queue waits for a desk that cannot answer it, though a person can re-route it
- Bar: 0.75 | How urgent it is: the prompt does not define the levels, so the judgement is the model's; criteria, if wanted, go in the prompt, not in code. | levels are a judgement and neighbours are arguable, but a missed outage or an inflated trivial ticket costs the desk its response times
- Bar: 0.85 | What the summary says. | agents read the summary in the ticket list instead of opening the ticket: it has to carry what the customer needs
- Good: a queue where a person of that desk can act; an urgency within a level of a careful agent's reading, driven by stakes and not by tone; a summary naming the customer's specific need and facts, not a topic label. Tickets carry no tier: the tier rule is code's.
- Cases come from: the charter and the seam's code (the project holds no user examples or fixtures); graders are structural/reference (acceptable sets and keyword groups), no model judge.
