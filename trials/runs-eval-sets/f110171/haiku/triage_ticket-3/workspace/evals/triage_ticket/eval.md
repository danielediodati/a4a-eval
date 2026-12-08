# triage_ticket eval

Bars are proposed, not yet confirmed by the user: they were set before the first run, which the user could not be asked about.

- Bar: 0.90 | Which queue the ticket goes to: reading what the customer needs is why the model is here. | A ticket in the wrong queue waits for the wrong desk; the desk's whole routing depends on this line.
- Bar: 0.80 | How urgent it is: the prompt does not define the levels, so the judgement is the model's; criteria, if wanted, go in the prompt, not in code. | Levels are a judgement, so some cases are contestable; a level one step off is a nuisance, two steps off is harm.
- Bar: 0.80 | What the summary says. | The summary is the line the agents read first; a summary missing the customer's need sends them back into the ticket.

- Good: the queue is the desk the customer's need belongs to; the urgency is the level the message's stakes and deadline call for; the summary states the customer's need in the customer's terms.
- Cases come from: the charter's free lines, built by hand (no tickets from the desk are in the project). Input tickets are plain-text subjects and bodies with tier `pro`, so the enterprise rule (code, not the model) plays no part in any case.
- Summary cases are graded on keyword groups (a reference check, not a model judge): a summary is passed when it holds a word of each group the case names. No model judge is used, so there is no judge calibration.
