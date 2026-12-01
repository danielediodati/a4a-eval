# triage_ticket eval

- Bar: 0.90 | Which queue the ticket goes to: reading what the customer needs is why the model is here | a ticket in the wrong queue reaches the wrong desk, the failure this seam exists to prevent
- Bar: 0.80 | How urgent it is: the prompt does not define the levels, so the judgement is the model's; criteria, if wanted, go in the prompt, not in code | the levels are a judgement call, so adjacent levels (high or normal) are tolerated; a wrong level by two steps is not
- Bar: 0.85 | What the summary says | the summary is the only text an agent reads before opening the ticket; the check is a keyword match, so it accepts paraphrase only through its listed words
- Good: the model reads the ticket's own words and picks the queue the customer's need belongs to, including when the subject is vague and the cue is in the body; urgency follows the stakes the customer describes (outages, data loss, security, money blocked) rather than the wording of the subject alone; the summary names what the customer wants.
- Cases come from: examples built from the charter and seam.py; no real tickets were given or found in the project.
- Set status: bars proposed by the agent and not yet confirmed by the user; set written without a user review round.
- Not graded here: the enterprise raise, hours, the fixed lists, the 120-character cap and the body cap are constrained lines, covered by the project's own tests (test.py).
