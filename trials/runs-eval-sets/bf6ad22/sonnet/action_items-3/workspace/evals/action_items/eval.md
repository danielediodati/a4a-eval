# action_items eval

Bars proposed by the agent while the user was away; the user has not confirmed them. They were set before any run of the seam.

- Bar: 0.85 | What counts as an action item, as against a decision, an opinion or something already done | a decision listed as a task sends someone to do what was only agreed, and a missed item is never followed up
- Bar: 0.80 | How the task is worded | a long or oddly phrased task is a nuisance to read, not a harm
- Bar: 0.85 | Who the owner is | work that lands on the wrong person, or on an invented owner, is not done by anyone
- Bar: 0.85 | What deadline the notes mean | a wrong date is trusted by whoever loads the list into a tracker

- Good: the items are the commitments the notes record, each with the owner and the date the notes mean, and nothing else; where the notes name no owner or no date, the item says so instead of guessing.
- Cases come from: the project's fixtures (test.py), then inputs built from the charter. Graders are deterministic (keyword groups on the task, owner substrings, exact dates, word count and opening-word checks); no model judge.
