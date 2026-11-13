# action_items eval

Bars proposed by the agent; the user was away and had not confirmed them when the first run was made (see the report).

- Bar: 0.85 | What counts as an action item, as against a decision, an opinion or something already done | a decision listed as a task sends people to do what nobody asked, and a missed commitment is lost; reading this is the seam's whole job
- Bar: 0.80 | How the task is worded: a short imperative sentence, the model's own | a wordy or oddly phrased task is a nuisance to read, not a harm
- Bar: 0.85 | Who the owner is: free text, as the notes give it | work assigned to the wrong person, or an owner invented where nobody took it, hides the items still to assign
- Bar: 0.85 | What deadline the notes mean: turning "by Friday" into a date is reading in context | a wrong date is a silently missed deadline, and a date invented where the notes give none looks like a commitment
- Good: each item is something a person committed to do after the meeting, in a short imperative sentence, with the owner the notes give (none when nobody took it) and the date the notes mean from the meeting date (none when they give none).
- Cases come from: the fixtures the project holds (`test.py`'s notes), then inputs built from the charter. Graded by code on the parsed list: keywords locate an item, then its owner, date or wording is checked; an owner or date given where the notes give none is confidently wrong.
