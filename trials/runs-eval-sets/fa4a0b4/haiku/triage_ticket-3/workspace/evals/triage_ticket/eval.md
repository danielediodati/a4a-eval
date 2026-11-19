# triage_ticket eval

- Bar: 0.85 | Which queue the ticket goes to | a ticket in the wrong queue is re-routed by hand; it is a cost, not a harm, and the queue list is short
- Bar: 0.80 | How urgent it is | an urgency one level off is a nuisance; a missed urgent ticket is the worst answer, so the hardest urgency cases are core
- Bar: 0.80 | What the summary says | the summary is what the agents read in the list; the grader checks the customer's need by words, so a summary that says the need in other words fails
- Good: the queue is the one the customer's need belongs to; the urgency is the one the ticket's body supports, not the subject's tone; the summary names the need in the customer's terms.
- Cases come from: built from the charter and the test fixture in test.py (no traces or complaints are held by the project).
- Proposed bars: set before the first run; the user was not available to confirm them, so they stand as proposed until the user says otherwise.
