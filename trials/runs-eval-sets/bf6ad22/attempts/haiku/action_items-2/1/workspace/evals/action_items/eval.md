# action_items eval

Proposed bars, not yet confirmed by the user; the first run is to wait for their confirmation.

- Bar: 0.80 | What counts as an action item, as against a decision, an opinion or something already done | a decision or an opinion listed as a task is a wrong item the owner must delete by hand
- Bar: 0.80 | How the task is worded: a short imperative sentence, the model's own | wording is free, but a task that reads as a status line is hard to act on in a tracker
- Bar: 0.80 | Who the owner is: free text, as the notes give it; one person or several, attendee or not | an owner the notes name, dropped or invented, sends the item to nobody
- Bar: 0.80 | What deadline the notes mean: turning "by Friday" into a date is reading in context | a wrong date sends a reminder on the wrong day

- Good: an item the notes commit someone to, worded as an action, with the owner and deadline the notes give.
- Cases come from: the charter's free lines only, built by hand from the charter; no real traces yet. Every check is deterministic, so no model judge is used.
