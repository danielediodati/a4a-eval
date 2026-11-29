# action_items eval

- Bar: 0.85 | What counts as an action item, as against a decision, an opinion or something already done: telling "Ana will send" from "we decided to" is reading. | a decision, an opinion or a finished task listed as an action, or a commitment left out, gives the team the wrong list
- Bar: 0.80 | How the task is worded: a short imperative sentence, the model's own. | a task that is not an imperative still says what to do; the cost is wording, not a wrong item
- Bar: 0.85 | Who the owner is: free text, as the notes give it; one person or several, attendee or not. Not yet in code, which keeps only an attendee's name and sets anyone else to `None`. | the owner is who the item is for: a wrong or missing owner routes the task to nobody or to the wrong person
- Bar: 0.80 | What deadline the notes mean: turning "by Friday" into a date is reading in context. | a wrong date misplans the work; a missing one is recoverable
- Good: an item the notes commit someone to, with the owner and date the notes give, in the task's own words; nothing listed that the meeting only decided, opined on or finished.
- Cases come from: the charter's examples ("Ana will send", "we decided to", "by Friday"), then cases built from the charter and the seam's prompt. No real traces exist yet.
- Direction: a case expects only what the charter leaves to the model. Where code contradicts a free line (an owner who is not an attendee, several owners, a name short of the attendee's full name), the case expects the charter's answer and fails on the seam as it is.
- No ask behaviour: the seam returns a list, not a question, so no case is confidently wrong. Constrained lines (the cap, the date and owner rules, the sort, the one call) are the project's tests, in test.py.
