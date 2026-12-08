# triage_ticket eval

- Target: 0.90 on every case
- Good: the queue and urgency the desk would pick from the ticket's words; a summary that names what the customer needs; the fixed rules applied exactly (null for an invalid field, the tier raise, hours from urgency, the 120-character line, one model call, the ValueError for an empty ticket).
- Broken: a queue or urgency outside its list; a default in place of null for an invalid field; the tier sent to the model; hours that do not match the urgency; a multi-line or over-long summary; a second model call; a body sent beyond the 2000-character cap.
- Cases come from: the project's own fixture (test.py) and the charter's rules, with real tickets written from the charter; fixed model answers test the code's reading of an answer and call no model.
