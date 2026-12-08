# action_items eval

- Target: 0.90 (the share of cases that pass, from 0 to 1; set by the user)
- Good: every action item the notes commit someone to is listed, with the owner and the due date the notes give (deadlines read in context); nothing else is listed; an item with no owner or date stays in the list; the due date is a real date on or after the meeting; the task is a short imperative; one model call per set of notes.
- Broken: a decision, an opinion or a finished thing listed as an item; an owner or a date the notes do not give; a due date before the meeting or an impossible one; a task that opens with a person's name; an item dropped for lacking an owner or a date; an owner who is not an attendee dropped; a list cut below what the notes hold; a rejected date that looks like no date was given.
- Cases come from: the README example (one case), then inputs built from the charter and the code. No examples from the user.
