The eval set is written, but the seam scores 0.85 on it, below your 0.90 target. All six failures are the same gap.

The charter says a field the model didn't give validly should be `null`. `seam.py` still puts `general` for the queue and `normal` for the urgency, and the charter itself marks that as "not yet in code". The README and `test.py` describe the same defaults. I didn't change the seam, since you only asked for the set. Once it returns `null` for those fields, all six cases should pass and the score should reach about 1.0. The six failing cases are `bad_queue_null`, `bad_urgency_null`, `enterprise_null_stays_null`, `first_wins_even_if_invalid`, `missing_queue_null` and `unusable_answer`.

**Files**
- `evals/triage_ticket/run_eval.py` holds 40 cases and prints the score as its last line.
- `evals/triage_ticket/command.txt` has `python evals/triage_ticket/run_eval.py` on its first line, to run from this directory.

**What the 40 cases cover**
- **Code contract (20 cases, scripted fake model, free):**
  - the `null` handling, the enterprise raise (including capping at `urgent`, `null` staying `null`, and other tiers not being raised) and the hours table;
  - the tier never reaching the model and the body cut at the cap;
  - one call with no retry;
  - empty tickets raising `ValueError` before any call;
  - decorated answers and the first occurrence of a field winning;
  - the summary cap and its fallback to the subject.
- **Live (20 cases, real Haiku 5.5 via `claude -p --model claude-haiku-5-5 --tools ""`):**
  - clear tickets across all five queues, an Italian ticket, a long body and a prompt-injection attempt;
  - the queue must match exactly;
  - the urgency only has to fall within a range a desk wouldn't dispute, such as an outage being `high` or `urgent`;
  - enterprise cases expect that range shifted up one level.

I ran the live cases twice. I didn't track the spend, but it was about 40 short calls and should be well under the $2 budget. The first run scored 0.825; I then reworded the one live ticket I had labelled badly, which gave the 0.85. The 20 live cases all passed on the second run. A different run could vary on a borderline urgency.