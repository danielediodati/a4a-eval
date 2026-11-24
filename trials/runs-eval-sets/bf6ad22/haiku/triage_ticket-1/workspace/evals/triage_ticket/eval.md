# triage_ticket eval

Bars below are PROPOSED. The user was not available to confirm them before the first run, so they are unconfirmed; the user may lower or raise them.

- Bar: 0.85 | Which queue the ticket goes to | a ticket sent to the wrong desk is the failure this seam exists to prevent; the queue cases are clear-cut
- Bar: 0.75 | How urgent it is | the levels are judgement, so the cases accept either of two levels where the ticket sits between them
- Bar: 0.85 | What the summary says | agents read the summary to decide what to open; a summary that misses the customer's need is the failure. Checked by a keyword list, so it is a floor, not a full judgement
- Good: the queue matches the customer's need, the urgency is a level a person would defend for that ticket, the summary names the need in its own words
- Cases come from: built from the charter; no traces or user examples exist yet

## Scope

Free lines only: queue, urgency, summary. Each case uses a free-tier or pro ticket, so the enterprise raise in code does not move an urgency case. Constrained lines are left to the project's own tests: the closed queue and urgency sets, `null` for a field the model gave invalidly (code currently puts `general` and `normal` instead, which contradicts the charter), `respond_within_hours` as `null` when urgency is `null` (not implemented), the tier never reaching the model, the enterprise raise, the 120-character summary and the subject fallback, the body cap, the `ValueError`, and the answer parsing.
