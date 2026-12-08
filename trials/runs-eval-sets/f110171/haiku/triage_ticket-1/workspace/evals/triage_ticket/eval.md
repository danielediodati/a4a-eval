# triage_ticket eval

Bars proposed by the agent, not yet confirmed by the user (the user was away when they were set).

- Bar: 0.85 | Which queue the ticket goes to | a misrouted ticket is a delay the customer feels and an agent has to re-route it
- Bar: 0.75 | How urgent it is | urgency is a judgement with no fixed criteria in the prompt, and reasonable readers disagree on the middle levels
- Bar: 0.85 | What the summary says | agents scan the summary in the ticket list to decide what to open first

- Good: a queue the customer's need points to; an urgency a reasonable agent would accept; a summary that names what the customer needs, not a copy of the subject.
- Cases come from: the fixture in test.py, then cases built from the charter and the seam's code. No real tickets were available.
- Each grader checks only the field its case names. Summary is graded by keyword (any of a list), not by a model judge: no judge endpoint was available, so the summary check is coarser than a rubric.
