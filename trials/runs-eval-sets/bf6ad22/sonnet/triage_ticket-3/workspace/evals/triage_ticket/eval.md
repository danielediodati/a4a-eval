# triage_ticket eval

- Bar: 0.90 | Which queue the ticket goes to | a ticket in the wrong queue waits for a person who cannot help; the desk's queues are distinct, and most tickets have one clear answer
- Bar: 0.85 | How urgent it is | the prompt defines no levels, so adjacent levels are accepted; but missing an outage or a deadline, or raising a shouting trivial ticket, costs the desk its response times
- Bar: 0.85 | What the summary says | agents read it in the ticket list instead of the ticket: the key facts and the ask must be in it, within 120 characters
- Good: the queue is the one that can resolve the ticket, by what the customer needs and not by the subject or tone; the urgency follows the real stakes (outage, data loss, security, a deadline), not the customer's shouting or calm; the summary keeps the facts the agent needs (ids, amounts, the ask), in one line.
- Cases come from: the charter and the code (no user examples, fixtures or logs exist in the project); the tickets are built, each with an answer set written before any run. Subjects are often vague, so that the body decides. No ticket is `enterprise`: code raises that tier after the model, and it is the project's tests' to cover.
- Grading: deterministic (accepted sets for queue and urgency, required words for the summary); no model judge.
