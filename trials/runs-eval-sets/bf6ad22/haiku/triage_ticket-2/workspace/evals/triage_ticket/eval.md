# triage_ticket eval

Bars proposed by the agent, not yet confirmed by the user. Each is a free line of charter.md.

- Bar: 0.85 | Which queue the ticket goes to | a ticket in the wrong queue sits until someone moves it
- Bar: 0.75 | How urgent it is | the levels have a real boundary (high against urgent), so the bar allows near misses; a wrong level moves the response time
- Bar: 0.85 | What the summary says | agents read the summary in the list; one that misses the customer's need sends them into the ticket blind

Good: the queue is where the customer's need is, not where their subject line points; the urgency is the judgement of the words of the ticket; the summary names what the customer needs in its own words.

Cases come from: examples built from the charter. Summary cases are graded by a keyword check (any of several words), which can refuse a valid paraphrase; a judge would be stronger but has not been built or calibrated here.
