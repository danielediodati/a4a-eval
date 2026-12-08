# triage_ticket eval

- Target: 0.90 on every case
- Good: the queue and urgency a support lead would pick for an unambiguous ticket (urgent for an outage or a hijacked account, low for a "no rush" idea), and a summary that keeps the ticket's specific detail, not just its subject.
- Broken: a value outside the lists, or a default where the field should be `null`; enterprise raised twice or its tier seen by the model; wrong hours; a summary over 120 characters or on several lines; more than one model call; the body not cut at the cap; an empty ticket reaching the model; an answer misread (case, markup, first occurrence).
- Cases come from: the fixture ticket of `test.py`, then tickets built from the charter. 104 of 125 cases carry a fixed model answer and call no model; 21 call the seam's model.

Rebuild with `python evals/triage_ticket/make_cases.py` and `make_breaks.py`.
