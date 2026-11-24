# action_items eval

- Bar: 0.85 | What counts as an action item, as against a decision, an opinion or something already done | listing a decision as a task sends someone to redo what is settled, and a missed commitment is lost for good; both are the point of the tool
- Bar: 0.80 | How the task is worded: a short imperative sentence, the model's own. | wording is read by people but a clumsy sentence still tells them what to do
- Bar: 0.85 | Who the owner is: free text, as the notes give it; one person or several, attendee or not. | a wrong owner sends the work to someone who never took it; an invented owner hides an item still to assign
- Bar: 0.85 | What deadline the notes mean | a wrong date is worse than none: it is trusted and missed

- Good: every item is something a person committed to do after the meeting; its task is a short imperative sentence; its owner is who the notes say (free text, an attendee or not, one or several) and none where nobody took it; its due date is the date the notes mean from the meeting date, and none where the notes give no date.
- Cases come from: the charter and the seam's code (no examples given by the user, no fixtures or logs in the project). Every case is single-turn, one set of notes through the seam.
- Grader: deterministic. It reads the items the seam returns (task, owner, due), matches an item by words of its task, then checks its owner tokens and ISO due date; a null owner or due filled in by the seam counts as confidently wrong.
- Status: bars proposed by the agent while the user was away; not confirmed by them.
