# triage_ticket eval

Bars proposed by the agent before the first run; not yet confirmed by the user, who was away.

- Bar: 0.90 | Which queue the ticket goes to | a misrouted ticket waits in the wrong team's list and its deadline runs while it is passed on
- Bar: 0.80 | How urgent it is | the levels are not defined in the prompt, so neighbouring levels are debatable even where the case allows two
- Bar: 0.85 | What the summary says | agents pick tickets from the list by the summary, but they open the ticket before acting
- Good: the queue of the team that can act on the need; an urgency set by the real impact, not by the tone; a summary naming what the customer needs and inventing nothing
- Cases come from: the project's test fixtures, then inputs built from the charter and the code
