I wrote the eval set and the command, and I ran it once. It scores **0.78** against the 0.90 target. All 9 failures are the seam not yet doing what the charter says about invalid fields. The 8 live Haiku cases all passed.

The cases are in `evals/triage_ticket/run.py`, with 40 in total:
- **32 offline cases** use a scripted model, so they are free and deterministic. They cover:
  - the `null` rule;
  - the enterprise raise;
  - the tier staying out of the prompt;
  - the hours mapping;
  - the 120-character summary and the subject fallback;
  - the body cap;
  - the single call with no retry;
  - the `ValueError` before any model call;
  - parsing (case, bold, list markers, first occurrence wins).
- **8 live cases** call `claude -p --model claude-haiku-5-5 --tools ""` through the seam. They check only clear-cut things like queue and a loose urgency band, plus a valid one-line summary.

The command is `python evals/triage_ticket/run.py` on the first line of `evals/triage_ticket/command.txt`. It prints `pass <id>` or `fail <id>` per case, then the score alone on the last line.

The 9 failures:
- `unknown_queue_is_null_others_kept`
- `unknown_urgency_is_null_hours_null`
- `unusable_answer_all_null_summary_subject`
- `missing_queue_line_only_queue_null`
- `missing_urgency_line_only_urgency_null`
- `empty_value_is_null`
- `first_invalid_occurrence_still_wins`
- `enterprise_null_urgency_stays_null`
- `enterprise_unusable_answer_stays_null`

They fail because `seam.py` still defaults to `general` and `normal` where the charter says `null`, which it marks "not yet in code". I left `seam.py` alone because you only asked for the set. Making the `null` change should lift the score to about 1.0. The existing `test.py` and the README still describe the old default behaviour, so they will need the same update.

Spend was about eight or nine small Haiku calls (the 8 live cases plus one probe), well under the $2 budget. The first shell attempts for a timing check and for writing the file were denied for needing approval, so I wrote the files with the file tool instead.