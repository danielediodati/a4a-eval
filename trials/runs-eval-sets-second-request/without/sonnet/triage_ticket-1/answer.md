The eval set is written and runs. It scores **0.85** (41 of 48) on the current `seam.py`, below the 0.90 target.

All 7 failures come from one charter rule the code doesn't follow yet. The charter says a field the model didn't give validly is `null`, never a default, and `seam.py` still puts `general` and `normal` there. The failing cases:
- invalid queue
- invalid urgency
- missing queue
- missing urgency
- an unusable answer
- enterprise with a null urgency (it becomes `high` instead of staying `null`)
- enterprise with a null queue

The fix is in `seam.py`: `_choice` should return `None`, and the enterprise raise and the hours lookup should skip a `None` urgency. I haven't changed `seam.py`. That should bring the score to 1.00, but I haven't tried it.

- **Command:** `python evals/triage_ticket/run.py` is on the first line of `evals/triage_ticket/command.txt`. Run it from this directory. The score is the last line, a bare number.
- **Cases:** the set is in `evals/triage_ticket/run.py`.
  - **32 scripted cases:** these use a fake model and cost nothing. They cover the charter's constrained parts:
    - the `null` rules
    - hours from urgency
    - the enterprise raise
    - tier never reaching the model
    - the 120-character summary and the subject fallback
    - body cut to a cap, checked as "a very long body is cut", so raising the cap won't break it
    - empty tickets raising `ValueError` before any model call
    - parsing: case, bold or list markers, and the first occurrence winning
  - **16 live Haiku 5.5 cases:** these use clear-cut tickets and check the queue, a valid urgency with matching hours, a one-line summary of at most 120 characters, that the tier doesn't reach the model, and one model call. Urgency level and summary wording are the model's call, so I don't grade them. Two of the tickets have long bodies.
- **Cost:** each live call costs about $0.0005, so one full run is around $0.01. I ran it once, so I spent about $0.01 of the $2.