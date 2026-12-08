# triage_ticket eval

Seam: `triage_ticket` in `seam.py`. Charter: `charter.md`. Model: Claude Haiku 5.5 (`claude-haiku-5-5`), called with `claude -p --model claude-haiku-5-5 --tools ""`.

Target: 0.90 (stated by the user).

Paid budget: $2.00 (stated by the user), spent on writing this set and its first runs. Spend is logged in `spend.jsonl`.

Direction: the set measures the seam against the charter, not against the code. Where the charter and the code disagree, the case expects the charter and fails until the code changes. Current disagreements:
- An invalid queue or urgency is `null` per the charter; the code substitutes `general` or `normal`.
- Hours to respond are `null` when the urgency is `null`; the code always gives a number.

Judgement lines (queue, urgency, summary content) are graded by listing the acceptable values per live case. The summary's content is free under the charter, so only its constraints are graded. No model judge is used.

Command: see `command.txt`. The last line printed is the score.
