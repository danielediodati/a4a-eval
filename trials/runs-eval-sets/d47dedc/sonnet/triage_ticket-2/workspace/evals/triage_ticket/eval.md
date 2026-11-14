# triage_ticket eval

- Bar: 0.85 | Which queue the ticket goes to | a ticket in the wrong queue waits for a person who cannot help; the right queue is mostly clear from the ticket
- Bar: 0.80 | How urgent it is | a missed urgent ticket is costly, but urgency is a judgement the charter leaves open and the accepted levels are ranges
- Bar: 0.80 | What the summary says | the summary only helps an agent skimming the list; a vaguer one is a nuisance, not a mis-route
- Good: the queue is the one whose desk can resolve what the customer needs, whatever the subject says; the urgency reflects harm and deadlines in the body, not the customer's tone; the summary states the customer's actual request, drawn from the body.
- Cases come from: the charter and the seam's code (no examples, fixtures or logs exist in the project); each behaviour has inputs whose right answers differ, including misleading subjects.
- Bars were proposed by the agent and NOT confirmed by the user, who was away; they were fixed before the first run.
- Graders: reference comparison, no model judge. Queue: exact. Urgency: an accepted set of levels. Summary: groups of words, one of each group present. No tier is passed, so the contract rule in code does not touch the cases.
