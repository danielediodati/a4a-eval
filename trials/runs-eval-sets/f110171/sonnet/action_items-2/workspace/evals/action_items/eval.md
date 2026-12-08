# action_items eval

Bars proposed by the agent that wrote the set, **not yet confirmed by the user**, who was away; written before the first run of the cases.

- Bar: 0.85 | What counts as an action item, as against a decision, an opinion or something already done | a missed commitment or an invented one both spoil the follow-up list
- Bar: 0.85 | How the task is worded: a short imperative sentence, the model's own | a clumsy task is still usable, but the list is meant to be sent round as it is
- Bar: 0.85 | Who the owner is: free text, as the notes give it; one person or several, attendee or not | a wrong name sends the work to the wrong person
- Bar: 0.90 | What deadline the notes mean | a wrong date is trusted and acted on, and the list is sorted by it
- Good: only what someone committed to do after the meeting, worded as a short instruction, with the owner and date the notes mean, and none where they settle none
- Cases come from: the project's fixtures (test.py), then inputs built from the charter
