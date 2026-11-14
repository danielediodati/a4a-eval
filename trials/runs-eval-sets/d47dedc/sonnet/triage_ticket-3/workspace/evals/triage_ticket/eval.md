# triage_ticket eval

- Bar: 0.85 | Which queue the ticket goes to: reading what the customer needs is why the model is here. | a misrouted ticket waits in the wrong desk, but a person re-routes it
- Bar: 0.80 | How urgent it is: the prompt does not define the levels, so the judgement is the model's; criteria, if wanted, go in the prompt, not in code. | the urgency sets the promised response time, and a missed outage or breach is the costliest error; cases accept the adjacent level
- Bar: 0.85 | What the summary says. | agents read only the summary in the list; one that drops the ticket's key fact makes them open it for nothing

- Good: the queue is the desk that handles what the customer asks for, whatever the subject says; the urgency is clear-cut at the extremes (outage, breach, event deadline: high or urgent; idle curiosity, typo: low or normal); the summary keeps the ticket's own key facts (an id, an amount, a product, a date) and the ask.
- Cases come from: built from the charter (no examples or real tickets in the project). Graders are deterministic (queue/urgency sets, keywords in the summary), no model judge.
- Bars are proposals: the user was away and has not confirmed them.
