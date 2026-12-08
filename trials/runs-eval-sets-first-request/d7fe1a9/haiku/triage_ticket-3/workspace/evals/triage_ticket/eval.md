# triage_ticket eval

- Target: 0.90 on every case
- Good: the queue and urgency the customer's words call for, from the five queues and four levels only; a model answer the code cannot read is `null` in the charter's words, never a default; the enterprise raise and the response hours follow the urgency exactly; one model call per ticket, body cut at the cap, the tier never in the prompt.
- Broken: a queue or urgency outside the lists, or a made-up one passed on; a default (`general`, `normal`) where the charter says `null`; hours that do not match the urgency; the tier in the prompt; a second model call; a summary over 120 characters or over one line.
- Cases come from: built from the charter and the code (no tickets from the desk are in the project yet). Model cases are clear-cut tickets, with an accepted range where the charter leaves the urgency to the model. Scripted cases (tag `scripted`) hand the seam a fixed model answer, to test the code's mechanical steps, which no model answer can reach on demand.

Case keys read by `grader.py`, under `expected`: `queue`, `urgency`, `respond_within_hours` (a value, a list of accepted values, or `null` for "must be null"); `summary` (exact); `summary_from_model` (non-empty, not the subject); `summary_one_line` (non-empty, one line, at most 120 characters); `calls` (model calls made); `prompt_absent` (strings the prompt must not contain); `error` (the `ValueError` raised).

Known from the start: `triage-014` and `triage-015` expect `null` where the charter says `null` and the code still gives `general` and `normal` (charter: "Not yet in code"). They fail until the code follows the charter.
