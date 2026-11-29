# triage_ticket eval

- Bar: 0.85 | Which queue the ticket goes to: reading what the customer needs is why the model is here. | a ticket sent to the wrong desk waits there until someone moves it
- Bar: 0.80 | How urgent it is: the prompt does not define the levels, so the judgement is the model's; criteria, if wanted, go in the prompt, not in code. | the levels are a judgement with no rule to check, and a level one off costs a few hours
- Bar: 0.80 | What the summary says. | the summary is the only line the agent reads in the ticket list
- Good: the queue is the desk the customer's need belongs to, judged from the subject and the body together; the urgency is the level the ticket's own words call for, not a word in its subject; the summary names what the customer needs in one sentence.
- Cases come from: the test.py fixture ticket; then cases built from the charter, the subject and body written apart from any run of the seam. Each behaviour's cases call for different right answers across the queues and levels, and some put the signal late in the body, past the 60-character cap used by the context breaks.
- Grading: deterministic. Queue and urgency are checked exactly (urgency against the list of levels the case accepts); the summary is checked for the words of the need, as regular expressions. No model judge.
- Not in the set: a case where the right answer is to ask. The seam's format has no way to ask, so no such case is written.
- Constrained lines of the charter (enterprise raise, the hours, the summary's length and fallback, the ValueError, the body cap, the null rule for an invalid field) are not behaviours here: the project's tests cover them (test.py).
