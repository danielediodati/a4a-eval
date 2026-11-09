# triage_ticket eval

- Target: 0.90 on every case
- Good: the queue is the one a desk agent would pick for what the customer needs; the urgency matches how much the situation hurts the customer (outage or money lost: high or urgent; a suggestion: low or normal); the summary says what the customer needs, in the customer's terms. Free decisions are graded by the set of answers a sensible agent accepts, never by one wording.
- Broken: a queue or urgency outside the lists, or a default (`general`, `normal`) in place of `null`; hours that do not follow the urgency; the tier seen in the prompt, or an enterprise ticket not raised exactly one level (capped at `urgent`); a summary over 120 characters or on several lines, or blank instead of the subject; more or fewer than one model call, or a body past the cap sent; an empty ticket reaching the model, or a decorated / repeated field misread.
- Cases come from: test.py tickets and answers (the project's own inputs), then inputs built from the charter and the code. 13 live cases run the real model; 20 stubbed cases fix the model's answer to test the code's lines (null, tier, hours, summary, cap, parsing) exactly.
- Score: the share of cases that pass by majority of k runs, printed by `python evals/triage_ticket/score.py`.
- Cases that fail from the start, by design: the charter says `null` where the code defaults to `general` / `normal`.
