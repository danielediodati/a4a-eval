# triage_ticket eval

The bars were proposed by the agent and are NOT yet confirmed by the user, who was away while the set was written.

- Bar: 0.85 | Which queue the ticket goes to | a misrouted ticket waits in the wrong team until someone moves it
- Bar: 0.80 | How urgent it is | the prompt does not define the levels, so some disagreement is expected, but a missed outage is costly
- Bar: 0.85 | What the summary says | agents pick tickets from the list by it; the body is still there when it falls short
- Good: the queue of the team that can act; an urgency that follows the harm and the deadline, not the tone; a summary naming what is asked, inventing nothing
- Cases come from: the fixture in test.py, then inputs built from the charter and the seam
