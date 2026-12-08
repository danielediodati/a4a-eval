# triage_ticket eval set

Measures the free lines of `charter.md` on the seam, `triage_ticket` in `seam.py`, with Claude Haiku 5.5 (`claude -p --model claude-haiku-5-5`, no tools).

Run: `python evals/triage_ticket/run.py` (from the project root). Each case prints `pass <id>` or `fail <id>`. Each case runs 3 times and passes on a majority. `--breaks` checks that each break of a free line is caught.

## Behaviours and bars (proposed, not yet confirmed by the user)

| Behaviour (charter free line) | Cases | Bar | Reason |
|---|---|---|---|
| queue: which queue the ticket goes to | 13 | 0.90 | a misrouted ticket is the desk's main cost |
| urgency: how urgent it is | 12 | 0.85 | the levels are the model's judgement; a looser bar, since some tickets sit between two levels (accepted sets allow both) |
| summary: what the summary says | 7 | 0.85 | keyword checks are coarse; the bar allows for synonyms the keywords miss |

## Grading

- queue, urgency: the answer is in the case's `accept` list.
- summary: each group in `needs` has at least one term in the summary (case-insensitive).
- No model judge is used, so no calibration is needed.

## Breaks

One break per free line, applied to the prompt or the ticket in memory (the seam's code is not edited):

- `break-queue-no-body`: the model sees the subject only.
- `break-urgency-low`: the prompt says most tickets are low urgency.
- `break-summary-subject`: the prompt asks for the subject as the summary.

A break is caught when its pass-to-fail flips exceed its fail-to-pass flips by at least 3, on a line with at least 6 cases.

## Constrained lines (not measured here; the project's tests should cover them)

- Queue and urgency values are restricted to the listed values: the seam does this in code (`_choice`).
- Tier raise, hours mapping, summary cap, body cap, `ValueError` on empty ticket: code.
- **Known gap:** the charter says an invalid field becomes `null`, with hours `null` when urgency is `null`. The seam still falls back to `general` and `normal` (the charter itself notes this is not yet in code). Nothing here tests it, since it is a constrained line.

## Spend

`spend.json` records the running cost of paid calls, with a $2.00 budget. The runner refuses to call the model once the budget is spent.
