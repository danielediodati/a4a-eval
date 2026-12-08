# action_items eval

- Bar: 0.80 | What counts as an action item | a decision or an opinion logged as a task sends the team after something nobody agreed to
- Bar: 0.80 | How the task is worded | a task written as a statement rather than an instruction is still usable, so the harm is small
- Bar: 0.80 | Who the owner is | an item the meeting most needs assigned is the one that loses its owner when it is not named in the list
- Bar: 0.85 | What deadline the notes mean | a wrong date sends the team to the wrong day, and the date is the thing they plan around
- Good: one item for each real commitment in the notes and none for a decision, an opinion or something already done; a task that opens with a verb; the owner as the notes name them, one person or several; the deadline the notes mean, read against the meeting's date.
- Cases come from: the charter's own examples, then cases built from the charter and the seam's prompt. No real traces yet.
- Proposed by the agent, not yet confirmed by the user: the bars above were written before the first run, and need the user's confirmation.
- Known from the charter: the owner cases with a non-attendee or several owners fail on the seam as it is, because the code keeps only an attendee's name and sets anyone else to None. These fail from the start and are reported as such, not as model failures.
