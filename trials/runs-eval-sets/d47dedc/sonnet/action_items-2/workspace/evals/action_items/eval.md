# action_items eval

Bars below were proposed by the agent; the user was away and has not confirmed them. They were written before any run.

- Bar: 0.85 | What counts as an action item, as against a decision, an opinion or something already done | a decision or a finished job on a follow-up list that is sent round is noise people act on; a missed commitment is dropped for good
- Bar: 0.80 | How the task is worded: a short imperative sentence, the model's own | a wordy or non-imperative task is a nuisance to read, the item is still there
- Bar: 0.85 | Who the owner is: free text, as the notes give it; one person or several, attendee or not | the wrong owner sends the work to the wrong person
- Bar: 0.85 | What deadline the notes mean: turning "by Friday" into a date is reading in context | a wrong date is trusted by the tracker and missed silently

- Good: every commitment in the notes, and only commitments, each as a short imperative task, with the owner and deadline the notes give and none invented; an owner or deadline the notes leave open stays none.
- Cases come from: the README and test.py examples, then cases built from the charter. No traces or logs exist yet.
- Graders: deterministic reference comparison on the list the seam returns (evals/action_items/grader.py); no model judge.
