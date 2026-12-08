# action_items eval

- Target: 0.90 on every case
- Good: the model separates commitments from decisions, opinions and done things; words each task as a short imperative; gives the owner as the notes give it (one or several, attendee or not); reads "by Friday" against the meeting date.
- Broken: an item dropped for lacking an owner or date; a past or impossible due kept as a date; a rejected due indistinguishable from none; a task over 120 characters, or cut mid-word; more than one model call, or a call on empty notes; duplicates of the same task and owner; undated items before dated ones, or dates out of order; items capped at 10.
- Cases come from: the charter and the seam's code (no examples from the user, no fixtures or logs in the project). Charter-constrained lines run on a canned model answer (free, deterministic); free lines run on Claude Haiku 5.5 via `claude -p`, no tools.
- Grader: structural checks and reference comparison (`grader.py`), no model judge.
- Runs: `python evals/action_items/score.py`; the last line is the share of cases that pass.
