# action_items eval

- Target: 0.90 on every case
- Good: the model reads the notes right: only commitments become items (not decisions, opinions or finished work); tasks are short imperatives; owners are given as the notes give them, several or outside the meeting included; deadlines are the dates the notes mean, read against the meeting date.
- Broken: an item dropped for lacking an owner or a date; a due date before the meeting; a rejected date indistinguishable from none; a task over 120 characters or cut mid-word; items capped; a repeated task for the same owner listed twice; undated items before dated ones or dates out of order; more than one model call, or a call for empty notes.
- Cases come from: the README example, test.py, then cases built from the charter (no real logs in the project). Graders are deterministic (structural checks plus reference comparison on keywords, owners and dates); no model judge.
- Command: `python evals/action_items/run_set.py` (last line: the score; one run per case, `--k 3` for majority of three).
