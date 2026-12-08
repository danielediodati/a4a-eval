# triage_ticket eval

- Target: 0.90 on every case
- Good: the queue and the urgency the customer's words call for; every line the charter constrains holds on every answer (lists, null, hours, tier, one call, cap, summary length).
- Broken: a queue or urgency outside its list; a default where the model gave no valid field; the tier sent to the model, or the enterprise raise applied on top of a raise; hours that do not follow the urgency; a summary of more than one line or 120 characters; a second model call; a body read past the cap; a ticket with neither subject nor body sent to the model.
- Cases come from: the fixture in test.py, then built from the charter (the user gave no examples).
