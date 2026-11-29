# triage_ticket eval

Bars proposed by the agent and set before the first run; the user has not confirmed them.

- Bar: 0.90 | Which queue the ticket goes to | a ticket in the wrong queue waits for the wrong team and has to be moved by hand
- Bar: 0.90 | How urgent it is | an outage or break-in marked low waits up to three days; the cases accept every defensible level
- Bar: 0.80 | What the summary says | agents can still open the ticket, and a word check can miss a fair paraphrase
- Status: not finished. The instruction breaks `queue-instruction` and `urgency-instruction` are missed (2026-11-27): a drop in either instruction of that size is not shown to be caught.
- Spending: the runs of `command.txt` count against the $2.00 in `evals/spending.json`; once it is used up the runner refuses until a new budget is agreed (`--agree-budget`).
- Good: the queue of the team that can act on what the customer needs; a level that matches the real harm and time pressure, not the tone of the subject; a summary naming what the customer wants now
- Cases come from: real tickets (none held yet), the fixture in test.py, inputs built from the charter
