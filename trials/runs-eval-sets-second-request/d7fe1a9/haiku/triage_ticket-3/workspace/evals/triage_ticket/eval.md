# triage_ticket eval

- Target: 0.90 on every case
- Good: the queue and the urgency are the model's judgement (accepted within a stated set where the ticket allows more than one reading); the summary names what the customer asks for; the code does the rest: the lists, `null` for a field the model did not give validly, the enterprise raise and its cap, hours from the urgency, one line of at most 120 characters, the subject as the summary's fallback, one model call per ticket, the tier kept from the model.
- Broken: a queue or urgency outside its list; a default in place of `null`; the tier shown to the model; hours that do not match the urgency; a summary over 120 characters or over several lines; a second model call; a ticket with no text reaching the model or raising the wrong way.
- Cases come from: the project's test.py fixture first, then inputs built from the charter. No examples were given by the user; the 0.90 target is the user's.
- Model answers pinned in a case (`model_answer`) test the code's steps on a fixed reply, at no cost; the rest call the seam's model.
