# triage_ticket eval

- Bar: 0.90 | Which queue the ticket goes to | a ticket in the wrong queue reaches the wrong desk, the one error the desk cannot see
- Bar: 0.80 | How urgent it is | the prompt does not define the levels; a level one step off is a nuisance, so the cases accept the neighbouring level where the ticket allows it
- Bar: 0.80 | What the summary says | checked by keyword, a loose proxy for "what the customer needs"; the bar stays where it is until a judge grades it
- Good: the queue is the one the desk would pick; the urgency fits what the customer says is at stake; the summary names the customer's need, not the pleasantries around it
- Cases come from: the charter, built blind (no real tickets are in the project). Subjects of the summary cases hold none of the words the check looks for, so a summary copied from the subject fails.
- Not covered here: the constrained lines of the charter (the enum values, the enterprise raise, the hours, the cap, the ValueError). The project's tests cover them. Known gap: the charter says a field the model did not give validly is `null`; the code falls back to `general` and `normal`, as `README.md` says. No case tests this, since the model cannot be made to answer invalidly through the real call.
- Not built yet: the instruction and context breaks, and a model judge. The set is not finished by the skill's test until they are.
- Bars are proposed, not confirmed by the user: they were set before the first run, and the user has not yet reviewed them.
