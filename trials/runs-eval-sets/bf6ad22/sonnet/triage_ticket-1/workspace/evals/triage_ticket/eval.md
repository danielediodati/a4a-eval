# triage_ticket eval

- Bar: 0.85 | Which queue the ticket goes to | a ticket in the wrong queue waits for a person to re-route it, but the desk's five queues are distinct and most tickets have a clear one
- Bar: 0.75 | How urgent it is | levels are undefined in the prompt and neighbouring levels are a matter of taste, so the cases accept the neighbouring level only where the charter's wording leaves room; a missed outage is the costly error
- Bar: 0.80 | What the summary says | the summary is what the agent reads in the ticket list: it must carry the customer's actual need, though wording is free

- Good: the queue is the one that handles what the customer needs (not what the subject or the words used suggest); the urgency follows the impact on the customer, not the tone or the capital letters; the summary states the need, including facts only the body holds.
- Cases come from: the project's fixture (test.py), then tickets built from the charter. Subjects are often vague or misleading, so the body must be read. Tier is never in the prompt, and the cases use `free` and `pro` only: the enterprise raise is code's.
- Graders: reference comparison (rung 3), no model judge. Queue and urgency are checked against a list of accepted values; the summary against groups of stems, each group needing one stem in it.
- Not tested here, by design of the seam: a case where the right answer is to ask (the seam has no way to ask; an unclear ticket still gets a queue).
- Status: the bars above were proposed by the agent and not confirmed by the user before the first run, who was away; they were fixed before any result was seen.
