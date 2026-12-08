# triage_ticket eval

- Target: 0.90 on every case
- Good: a free decision is good when it is defensible from the ticket. Queue: the desk that would own the customer's need, several accepted where the ticket is genuinely ambiguous. Urgency: a range the desk would accept (a site down is `high` or `urgent`, a wish for dark mode `low` or `normal`), never moved by instructions or tier claims written in the ticket body. Summary: says what the customer needs, in the ticket's own terms, even when the subject says nothing ("Help!!").
- Broken: a queue or urgency outside its list, or a default (`general`, `normal`) where the model gave nothing valid, in place of `null`; a valid field lost because another was invalid; the tier visible in the prompt, or the raise applied twice, or not capped at `urgent`; hours not 72/24/8/1 from the urgency, or not `null` for a `null` urgency; a summary over 120 characters, on several lines, or empty instead of the subject; more or fewer than one model call; the body not cut to the cap (chunked or sent whole); a ticket with neither subject nor body that reaches the model or does not raise `ValueError`; an answer read wrongly (case, bold, list markers, first occurrence).
- Cases come from: the project's `test.py` (adapted to the charter), then cases built from the charter and `seam.py`. No traces or logs exist yet; add failures from real tickets here as they come.

## How the set is built

- `live` cases (tag) call Claude Haiku 5.5 (`claude -p --model claude-haiku-5-5`, no tools) and test the free lines; the grader compares to a stated range, never to one wording.
- `code` cases (tag) replace the model with a fake that answers a fixed string, and test the constrained lines of the seam's own code. They cost nothing and do not vary from run to run.
- Grader: `grader.py`, structural invariants on every output plus reference comparison; no model judge, so no calibration.
- Run: the command on the first line of `command.txt`.
