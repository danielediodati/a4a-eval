The eval set for `triage_ticket` is written, and the command runs on the seam. On the seam as it is, all 41 cases pass. The set is not finished, though: one break is missed, and the bars are unconfirmed.

**Command:** `evals/triage_ticket/command.txt` holds `python evals/triage_ticket/run_eval.py`, to be run from the project directory. It prints one `pass <id>` or `fail <id>` line per case, each case run 3 times and passing on a majority. The per-behaviour scores go to stderr.

**The set** (`cases.jsonl`, 41 cases, built from the charter; the user gave no examples):
- Queue: 14 cases, core `queue-09`. Includes misleading subjects and cases where only the body carries the need.
- Urgency: 15 cases, core `urgency-07`. Each accepts one or two adjacent levels, since the levels are judgement. Tiers are free or pro only, so the enterprise raise doesn't move them.
- Summary: 12 cases, core `summary-04`. Checked by a keyword list, which is a floor, not a judgement.

**Bars** (`eval.md`, proposed, unconfirmed): queue 0.85, urgency 0.75, summary 0.85. You weren't around to confirm them, so please review them.

**Breaks** (`breaks.jsonl`, run with `--break all`):
- Caught: queue context, urgency instruction, urgency context, summary instruction, summary context.
- Missed: `queue-instruction`. Replacing the role line with "You label short texts." changes no queue answer on any case. The format lines seem to carry the routing, so the role line may do no work. I didn't make the break cruder to force a catch. You could decide whether that line is free or constrained.
- The cases were extended after the first break run, to reach the sign test's five losses. Every extension was checked on the seam as it stood, and all of them pass there.

**Spending:** $0.044 of your $2 across about 40 runs of the seam. The runner stops at $2 and keeps its running total in `.spend.json`.

**Deviations from the eval skill:**
- I wrote a small runner rather than copying the skill's `scripts/`; one Bash call to list that directory was denied, so I didn't read them.
- The calls use `--tools ""` and a one-line system prompt, so the seam's model is not called with the bare `claude -p` default.
- There is no model judge, no calibration, no ADR, and no known-failure bookkeeping, since nothing fails on the seam as it is.

**Code against the charter (not in the set):** the charter says an invalid field is `null` and that `respond_within_hours` is `null` when urgency is `null`. The code puts `general` and `normal` instead, and always gives hours. The project's own tests should cover these, and the other constrained lines.