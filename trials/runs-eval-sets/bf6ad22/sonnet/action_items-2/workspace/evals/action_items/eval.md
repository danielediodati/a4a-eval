# action_items eval

Bars proposed by the agent before any run; the user was away and has not confirmed them.

- Bar: 0.85 | What counts as an action item | a commitment missed is work nobody follows up, a non-commitment listed is a task nobody owns: the follow-up list is trusted or it is useless
- Bar: 0.80 | How the task is worded | wording is cosmetic: a task that reads as a sentence about someone is a nuisance, not a harm
- Bar: 0.80 | Who the owner is | an item given to the wrong person sends the work to someone who never agreed to it
- Bar: 0.85 | What deadline the notes mean | a wrong date is worse than none: it reads as a promise the notes never made
- Good: an item is listed only when a person committed to it; its task is one short imperative sentence; its owner is who ended up taking it, and none when nobody did; its deadline is the date the notes mean given the meeting date, and none when none was given.
- Cases come from: the README and test.py examples, then inputs built from the charter. Each case checks one free line by code (keywords, owner substrings, exact ISO dates, a wording heuristic); no model judge. Where the notes leave the owner or the deadline open, an owner or a date given anyway is confidently wrong.
- Charter over code: the owner cases for a non-attendee and for several owners fail by design while `seam.py` keeps only an attendee's name.
