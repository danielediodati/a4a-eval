# action_items eval

- Bar: 0.85 | What counts as an action item, as against a decision, an opinion or something already done | a decision or a finished task listed as something to do sends people after things nobody agreed
- Bar: 0.80 | How the task is worded: a short imperative sentence, the model's own | the task is what the reader sees first; a clumsy wording is a nuisance, not a harm
- Bar: 0.80 | Who the owner is: free text, as the notes give it; one person or several, attendee or not | a wrong owner sends the item to the wrong person; the seam keeps only attendees, so the owner-not-attendee and several-owner cases fail until the code changes
- Bar: 0.90 | What deadline the notes mean: turning "by Friday" into a date is reading in context | a wrong date misleads the follow-up list, which is sorted by it

- Good: an item is one the notes commit a named person (or no one) to do after the meeting; its task names the thing, its owner is the person the notes name, its due date is the day the notes mean.
- Cases come from: the charter's own examples first ("Ana will send", "we decided to", "by Friday"), then cases built from the charter's free lines. No real traces yet.
- Direction: deterministic graders on `expected`; no model judge. Each case checks one free line. The constrained lines (owner and date are kept only when the code can check them, one call, no retry, the 120-character cut, the cap of 10) are the project's tests' to cover.
- Known failures at writing: owner-not-attendee (items-c06) and several owners (items-c07, items-c08) fail on the seam as it is, because the code keeps only an attendee's name.
