# action_items eval

Bars below were proposed by the agent and NOT confirmed by the user (nobody was available);
they were fixed before the first run. Confirm or change them.

- Bar: 0.85 | What counts as an action item, as against a decision, an opinion or something already done | an invented task sends someone to do work nobody agreed, a missed one is dropped silently
- Bar: 0.80 | How the task is worded: a short imperative sentence | a clumsy sentence is a nuisance, the task is still understood
- Bar: 0.80 | Who the owner is: free text, as the notes give it | a wrong owner sends the task to the wrong person; guessing one where nobody took it hides the item that still needs assigning
- Bar: 0.85 | What deadline the notes mean | a wrong date is a missed or invented deadline; a date made up where none was given is worse than none
- Good: the items the notes commit people to, none the notes only decided, mused or finished; each worded as a short imperative; owner as the notes name them (or none); the date the notes mean, or none when they give none.
- Cases come from: the charter (no examples or fixtures were given); all built from the charter, written before any run.
- Grader: deterministic reference comparison (grader.py), no model judge.
