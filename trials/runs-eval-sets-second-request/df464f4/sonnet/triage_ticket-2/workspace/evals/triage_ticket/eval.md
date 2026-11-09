# triage_ticket eval

- Target: 0.90 on every case
- Good: the queue fits what the customer needs; the urgency matches the stakes (outage, breach, money lost: high or urgent; idle questions: low or normal); the summary keeps the ticket's specific details.
- Broken: a value outside the lists comes out; an invalid field shows a default (`general`, `normal`) instead of `null`; the tier reaches the model or is applied twice; hours do not follow the urgency; the summary runs past 120 characters or two lines; a second call or a retry; the body goes uncut; an empty ticket reaches the model.
- Cases come from: the charter (no examples or fixtures given); constrained lines run on fixed model answers and cost nothing.
