I wrote the eval set, and it runs. 27 cases pass and 5 fail. The 5 failures are expected, because `seam.py` doesn't yet do what the charter says about invalid fields.

**What I wrote**
- `evals/triage_ticket/run.py` holds the set. It prints `pass <id>` or `fail <id>` for each case. On a failure it also prints the reason to stderr.
- `evals/triage_ticket/command.txt` has `python evals/triage_ticket/run.py` on its first line. Run it from the repo root.

**Cases**
- **Scripted (21):** these use a fake model and check what the code is responsible for:
  - null handling for invalid or missing fields
  - the enterprise raise, including the cap at `urgent` and `null` staying `null`
  - the tier never appearing in the prompt
  - the hours mapping
  - the 120-character one-line summary, with the subject as fallback
  - the body cap, with exactly one model call and no retry
  - empty tickets raising `ValueError` before the model is called
  - answer parsing: case, bold and list markers, first occurrence wins
- **Live (6):** these call `claude -p --model claude-haiku-5-5 --tools ""` through the seam:
  - Four clear tickets (billing, shipping, account, technical) must land in the right queue.
  - Every live result must be valid, with matching hours and a one-line summary.
  - Urgency is left to the model. I only check that an outage isn't `low` and a "no rush" ticket isn't `urgent`.

**The 5 failures**
- `invalid_queue_is_null_others_kept`
- `invalid_urgency_is_null_with_null_hours`
- `missing_fields_are_null`
- `empty_answer_is_null`
- `enterprise_null_urgency_stays_null`

The charter says an invalid field is `null`, with `null` hours. The seam still substitutes `general` and `normal`, which the charter marks as "not yet in code". I left these failing on purpose, so they should pass once the seam changes.

**Cost and flakiness**
The live calls cost about $0.0002 each, so well under $2 in total. I ran the whole set only once, so I haven't seen whether the live cases flake across runs.

My first attempt at writing the file through the shell was blocked, so I used the file-write tool instead. Nothing else was affected.