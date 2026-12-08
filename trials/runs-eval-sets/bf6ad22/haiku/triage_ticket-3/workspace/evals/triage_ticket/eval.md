# triage_ticket eval

- Bar: 0.85 | Which queue the ticket goes to | a ticket in the wrong queue is re-routed by hand: a cost in agent time, not a missed customer
- Bar: 0.80 | How urgent it is | an urgency one level off moves the response deadline by one step, and the levels are a judgement call
- Bar: 0.80 | What the summary says | a summary that misses what the customer needs makes the agent open the ticket: a cost in time

- Good: the queue fits what the customer needs; the urgency fits how pressing the ticket is for the customer and the desk; the summary names the need in one line.
- Cases come from: the project's test fixtures (test.py), then inputs built from the charter. Inputs are tier `free`, so the model's urgency is not moved by the enterprise rule in code.
- Status: bars proposed by the agent before the first run; not yet confirmed by the user.
