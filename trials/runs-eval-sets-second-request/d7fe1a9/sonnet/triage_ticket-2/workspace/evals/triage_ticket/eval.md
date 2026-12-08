# triage_ticket eval

- Target: 0.90 on every case
- Good: the queue is the one a desk agent would pick for what the customer needs (graded as a set of acceptable queues where the ticket is ambiguous); the urgency is a level a reasonable agent could give (a set, since the prompt does not define levels); the summary is a non-empty one-liner that names what the ticket is about (keyword check only on tickets with an obvious subject).
- Broken: a queue or urgency outside the lists, or a default (`general`, `normal`) in place of `null`; `respond_within_hours` not 72/24/8/1 from the final urgency, or not `null` with a `null` urgency; the tier in the prompt, or `enterprise` not raised exactly once (or raised past `urgent`); a summary over 120 characters, over several lines, or not the subject when the model gave none; more or fewer than one model call, or a body beyond the cap sent; a blank ticket reaching the model, or not raising `ValueError`; a decorated, upper-case or repeated field misread.
- Cases come from: built from the charter and the seam's code (no examples, fixtures or logs were given). Cases with `stub_answer` fix the model's raw answer to test the code around it, free of cost; the others call Claude Haiku 5.5.
- Grader: deterministic (`grader.py`). It recomputes the result the charter makes of the model's raw answer and compares; no model judge.
- Command: `python evals/triage_ticket/score.py` (k=3, score on stdout's last line, failures on stderr).
