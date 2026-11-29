# action_items eval

- Bar: 0.85 | What counts as an action item, as against a decision, an opinion or something already done | a decision or a finished item listed as a task, or a commitment left out, is the failure the follow-up list exists to prevent
- Bar: 0.85 | How the task is worded: a short imperative sentence, the model's own | a task in the wrong form is a cosmetic fault, but a list full of "Ana will ..." lines is hard to act on, so the bar is high
- Bar: 0.80 | Who the owner is: free text, as the notes give it; one person or several, attendee or not | a wrong owner sends the item to the wrong person; the code gap (non-attendees and several owners are dropped to None) is charter-noted and fails from the start
- Bar: 0.85 | What deadline the notes mean: turning "by Friday" into a date is reading in context | a wrong date misleads the task tracker, so the bar is as high as for what counts
- Good: an item is listed once, as a short imperative, under the person the notes give it, with the date the notes mean; decisions, opinions and finished things are not listed.
- Cases come from: the charter's free lines, built from it (no traces or user examples yet). Inputs differ in their right answers: commitments against decisions, owners by name and by pronoun, deadlines by weekday, week, month and none.
- Not in this set: a model judge (every grader is deterministic), and any case where the right answer is to ask: the charter has no asking behaviour.
