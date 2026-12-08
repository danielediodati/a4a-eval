# triage_ticket eval

Status: the bars below are proposed by the agent and are NOT yet confirmed by the user. They were set before any run of the seam.

- Bar: 0.90 | Which queue the ticket goes to | a ticket routed to the wrong desk waits for a second hand-off, and the customer repeats themselves
- Bar: 0.80 | How urgent it is | one level off is a nuisance, not a harm; the charter leaves the level to the model
- Bar: 0.80 | What the summary says | the agents read it in the ticket list; graded by term match, a weaker check than a judge, so the bar is not set higher
- Good: the queue and the urgency are the model's reading of what the customer needs; the summary names the customer's problem in the customer's terms
- Cases come from: built from the charter and the seam's code; no real tickets are held in the project yet

Behaviours left to code and to the project's own tests (constrained lines of the charter, not graded here):
- the queue and urgency fall back to `general` and `normal` when the model's answer is not a listed value; the charter says `null`. Not yet in code: the cases do not test it.
- the enterprise tier raises urgency one level, the tier never reaches the model
- respond_within_hours from urgency; summary length and one line; ValueError on an empty ticket; the first occurrence of a field wins
- the body cap of 2000 characters and one call per ticket
