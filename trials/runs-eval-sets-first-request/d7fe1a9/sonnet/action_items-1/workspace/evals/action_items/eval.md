# action_items eval

- Target: 0.90
- Good: the items are the commitments made in the notes and nothing else (no decisions, opinions or things already done); each task is a short imperative sentence; the owner is as the notes give it, attendee or not, one person or several; each deadline is the date the notes mean, read against the meeting date.
- Broken: an item without owner or date is dropped; a due date is invalid or before the meeting; a rejected due date looks like one never given; a task over 120 characters is not cut at a whole word with an ellipsis; the list is capped; the same task for the same owner appears twice (or two owners collapse into one); dated items are not first and soonest first; undated ones are reordered; the model is called more than once, or at all for blank notes; malformed answer lines are not skipped.
- Cases come from: built from the charter and the seam's code (no examples, fixtures or logs were given). Grader: reference comparison (`grader.py`), no model judge. Cases with a `stub_answer` test the code around the model and make no paid call.
- Run: `python evals/action_items/run.py` (see `command.txt`); the last line is the score.
