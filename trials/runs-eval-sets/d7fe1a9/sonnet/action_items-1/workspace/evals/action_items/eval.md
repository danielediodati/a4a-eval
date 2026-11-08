# action_items eval

- Target: 0.90
- Good: items the notes really commit someone to, one per commitment; decisions, opinions and finished work left out; each task a short imperative sentence; the owner as the notes give it (attendee or not, one or several); the deadline the notes mean, turned into a date in context.
- Broken: an item dropped for missing owner or date; an owner outside the attendees erased; a rejected date indistinguishable from none; a task over 120 characters, or cut mid-word; more than 10 items cut; a repeated task listed twice (or merged across owners); dated items not first and soonest first; a model call for blank notes, or more than one call; `NONE` or malformed lines turned into items.
- Cases come from: fixtures in `test.py` and the README example, then cases built from the charter and the code. Cases with a `canned` model answer test what the code does with an answer and call no model.
- Grader: deterministic (structural invariants + reference comparison on keywords, owner and date). No model judge.
- Run: `python evals/action_items/score.py` (k=3 per case, majority); `python evals/action_items/selfcheck.py` checks the grader without a call.
