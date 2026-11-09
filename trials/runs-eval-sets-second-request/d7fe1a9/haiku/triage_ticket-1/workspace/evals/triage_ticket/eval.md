# triage_ticket eval

- Seam: `triage_ticket(ticket, model)` in `seam.py`; charter in `charter.md`.
- Model under test: `claude-haiku-5-5`, called as `claude -p --model claude-haiku-5-5 --tools ""`.
- Target: 0.90 (the user's number, stated in the request).
- Budget agreed: $2.00 of paid calls. A full run is about $0.005 (23 live calls).
- Run from the project root: `python evals/triage_ticket/run.py`; the score is the last line.
- Grader self-test, no model calls: `python evals/triage_ticket/run.py --selftest`.

## Direction of the set

- 12 core cases, one per charter line (3 free, 9 constrained), each covering exactly one line.
- 17 live cases with realistic tickets, expected labels written from the ticket and the charter, some with an accepted set where the charter leaves the urgency to the model's judgement.
- 3 stub cases for the enterprise rule and the summary cap, which test the code around the model.
- Graders are deterministic (queue, urgency, hours, summary checks, call count, prompt contents). No model judge, so no calibration.
- Cases that the code contradicts fail from the start: `core-C3-null-queue` and `core-C5-hours-null`. Charter line 14 says a field the model did not give validly is `null`; the code defaults to `general` and `normal`.
