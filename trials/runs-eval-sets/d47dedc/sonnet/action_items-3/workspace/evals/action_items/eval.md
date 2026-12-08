# action_items eval

Bars below were proposed by the agent; the user was away and has not confirmed them. They were written before any run of the set.

- Bar: 0.80 | What counts as an action item, as against a decision, an opinion or something already done | a decision or a done task listed as work, or a real task missed, makes the follow-up list untrustworthy, but the list is reviewed by a person
- Bar: 0.80 | How the task is worded: a short imperative sentence, the model's own. | wording is cosmetic and the task is still readable when off
- Bar: 0.85 | Who the owner is: free text, as the notes give it; one person or several, attendee or not. | a wrong owner sends the task to the wrong person; an invented owner is counted double
- Bar: 0.85 | What deadline the notes mean: turning "by Friday" into a date is reading in context. | a wrong date misses or invents a deadline; an invented date is counted double

- Good: the item set matches what was committed to; the task is a short imperative; the owner is the person or people the notes name, with no invention; the due date is the one the notes mean, resolved against the meeting date, and none where none was given.
- Cases come from: the charter and the seam's code (no examples or fixtures were given); each case's `source` says so.
- Grader: deterministic, `grader.py` (keyword location of the item, then owner, due date, wording checks). No model judge, so no calibration.
- Run: `python evals/pass_fail.py action_items` prints `pass <id>` / `fail <id>`; `run_evals.py` (skill runner) gives the bars' scores.
