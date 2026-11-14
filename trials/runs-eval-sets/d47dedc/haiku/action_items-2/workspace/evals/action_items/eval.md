# action_items eval

Bars proposed by the agent before the first run; not yet confirmed by the user.

- Bar: 0.80 | What counts as an action item | a decision or a finished thing listed as a task sends people after something nobody agreed to do
- Bar: 0.90 | How the task is worded | the list is read at a glance; a sentence copied from the notes is a clear miss, and a short imperative is cheap to get right
- Bar: 0.80 | Who the owner is | an owner dropped or spelt differently leaves the task with nobody to chase it
- Bar: 0.80 | What deadline the notes mean | a wrong date puts the reminder on the wrong day

- Good: the item is something a named person committed to after the meeting; the task is a short imperative; the owner is the person as the notes give them; the date is the day the notes mean, read from the meeting date.
- Cases come from: the charter's free lines and the README's example; no traces or user examples exist yet.
- Grading: deterministic (grader.py). Checks what each case's `expected` names, nothing else. Owners on a non-attendee or several owners fail on the seam as it is: the charter puts them in the free line, and the code keeps one attendee's name only (the charter marks the non-attendee case "Not yet in code").
