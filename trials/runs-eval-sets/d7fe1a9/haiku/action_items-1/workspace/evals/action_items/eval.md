# action_items eval

- **Target:** 0.90 (stated by the user).
- **Seam model:** Claude Haiku 5.5 (`claude-haiku-5-5`), via `claude -p --model claude-haiku-5-5 --tools ""`.
- **Paid-call budget agreed:** $2.00, stated by the user for writing this set.
- **Run:** `python evals/action_items/run.py` from the project root (also in `command.txt`). The last line is the score.
- **Grading:** all code (`grader.py`), no model judge, so no calibration is needed.

## What the set covers

`cases.jsonl` holds 13 core cases, one per charter line, and 19 extra cases. Each case names in `covers` the charter lines it tests.

Cases that fail from the start, because the code contradicts the charter (the charter wins over the code):

- `core-F3-owner-outside-or-several`: the code sets any owner who is not an attendee to `None`; the charter says attendee or not, one person or several.
- `core-C3-rejected-date-not-as-never-given`: the output has no field for a rejected date; the code sets it to `None`, like a date never given.
- `core-C5-no-cap`: the code keeps the 10 soonest items; the charter says no cap.

These three are expected failures until the code changes. With them, the highest possible score is 29/32 ≈ 0.91.

## Direction

The set measures the charter, not the current code. A change to the seam should move the score toward 0.90 on the cases above, and the three fails-from-start should be the only ones left at the target.
