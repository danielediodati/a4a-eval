# triage_ticket eval

The bars were proposed by the agent that wrote the set, before the first run. The user was away and has not confirmed them.

- Bar: 0.90 | Which queue the ticket goes to | a misrouted ticket waits at the wrong desk and is bounced by hand before anyone helps
- Bar: 0.85 | How urgent it is | a breach or outage read as routine waits a day or more; the levels are undefined, so each case accepts a range
- Bar: 0.80 | What the summary says. | a weak summary costs an agent the time to open the ticket, which is still routed
- Good: the queue of what the customer needs, not of the first word that matches; urgency from the harm and the deadline, not the tone; a summary naming the need and inventing nothing
- Cases come from: real tickets (none held yet), the fixture of test.py, inputs built from the charter and the seam
