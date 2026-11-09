I wrote the eval set. On the current `seam.py` it scores **0.85** (39 of 46 cases pass), below the 0.90 target. I left the seam as it is.

The 7 failures come from the one place the charter and the code disagree. The charter says a queue or urgency the model didn't give validly is `null`, with `respond_within_hours` also `null`, and that a `null` urgency isn't raised for enterprise. The code still puts `general` and `normal`, as the charter itself notes. The failing cases are:
- `fake_unknown_queue_null`
- `fake_unknown_urgency_null`
- `fake_missing_queue_null`
- `fake_missing_urgency_null`
- `fake_unusable_answer`
- `fake_subject_fallback_capped`
- `fake_enterprise_null_urgency_stays_null`

I think the cases are right and the seam is behind, so I didn't loosen them to reach 0.90. Once the seam returns `null`, all 46 should pass. The `README` and `test.py` still describe the old fallback, so they will need the same update.

**Files** (all in `evals/triage_ticket/`):
- `command.txt` has `python evals/triage_ticket/run.py` on its first line. Run it from this directory. It prints a PASS or FAIL line per case, then a count, then the bare score as the last line.
- `cases.py` holds the 46 cases.
- `run.py` is the runner.

**What the cases cover:**
- **14 live cases:** these call the real model, `claude -p --model claude-haiku-5-5 --tools ""`, and make one call each.
  - They check only what the charter leaves free: queue on clear-cut tickets and urgency within a sensible range. The summary is checked only against its constraints.
  - Tickets include a subject-only one, a French body-only one, a prompt injection in the body, and two enterprise tickets.
- **25 scripted-model cases:** these check the rules exactly.
  - Parsing: decorated answers, and the first occurrence of a field winning.
  - Nulls: the `null` rules above.
  - Summary: the fallback to the subject and the 120-character cap.
  - Enterprise raise: each level, with `urgent` staying `urgent`, and no raise for pro, free or a missing tier.
  - Hours: the hours mapping.
- **4 prompt checks:** the tier never reaches the model, the body is cut at 2000 characters, a body just under the cap is kept, and there is one call per ticket.
- **3 empty-ticket cases:** each raises `ValueError` before any model call.

All 14 live cases passed on the one run I did. I haven't checked how much they vary between runs. Haiku calls are cheap, and the run cost far less than the $2 budget.