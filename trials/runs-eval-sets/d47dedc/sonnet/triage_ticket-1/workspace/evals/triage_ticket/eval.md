# triage_ticket eval

- Bar: 0.85 | Which queue the ticket goes to | a ticket in the wrong queue waits for a person who cannot solve it, but the desk re-routes it by hand
- Bar: 0.80 | How urgent it is | the levels are the model's judgement, so several cases accept two adjacent levels; a wrong level breaks the promised response time
- Bar: 0.80 | What the summary says | agents read only the summary in the list; it has to carry the ticket's specifics, within the first 120 characters that survive the cut

(The bars are proposed by the agent; the user was away and has not confirmed them.)

- Good: a queue that fits what the customer needs, not the subject's words; an urgency in the range the stakes and deadlines call for (the tier never reaches the model, so cases use `free`/`pro`); a summary that names the specifics of the request.
- Cases come from: the project's fixture (`test.py` ticket), then tickets built from the charter, on inputs whose right answers differ (every queue, every urgency level, misleading subjects, a long body).
- Graders: deterministic only. Queue and urgency by membership in the accepted set; summary by the presence of the ticket's key terms (alternatives allowed). No model judge, so no calibration.
- Not covered by cases: asking instead of guessing (the charter gives the model no way to ask).
