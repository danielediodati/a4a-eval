# triage_ticket eval

Bars proposed by the agent, with their reasons. Not yet confirmed by the user: they were away when the set was written.

- Bar: 0.85 | Which queue the ticket goes to | a ticket in the wrong queue reaches the wrong desk, the one call the desk relies on most
- Bar: 0.80 | How urgent it is | urgency is a judgement with real grey areas: a level off by one is a nuisance, not a harm
- Bar: 0.85 | What the summary says | agents read the summary in the ticket list to decide what to open first; one that misses the need wastes that

- Good: the queue, urgency and summary a careful support agent would give from the ticket as the customer wrote it. Accepted sets allow the defensible answers, not one only.
- Cases come from: the project's test.py fixture, then cases built from the charter. No traces or user examples exist yet.
- Not covered here: the constrained lines (the five queues, the four urgencies, the null rule, the enterprise raise, the response hours, the summary length, the body cap, the one call, the ValueError). Those go to the project's own tests.
