# triage_ticket eval

Bars proposed by the agent before the first run; **not yet confirmed by the user**.

- Bar: 0.90 | Which queue the ticket goes to | a misrouted ticket waits with the wrong team before anyone who can solve it sees it
- Bar: 0.85 | How urgent it is | a missed outage or breach is costly, but the levels are undefined, so some judgements are arguable
- Bar: 0.85 | What the summary says | a person still opens the ticket, so a weak summary costs time rather than harm
- Good: the queue of the customer's actual need, an urgency that follows the impact rather than the tone, a summary that states what the customer needs.
- Cases come from: the fixture in test.py, then inputs built from the charter. The enterprise tier is not used: raising it is code's job.
- No case where the right answer is to ask: the seam has no way to ask.
