# action_items eval

Bars are proposed by the agent and NOT yet confirmed by the user; they were written before the first run.

- Bar: 0.80 | What counts as an action item | a list that invents or drops items misleads whoever sends the follow-up
- Bar: 0.80 | How the task is worded | a sentence that carries the owner or the deadline is a wording slip, not a wrong item
- Bar: 0.80 | Who the owner is | a wrong owner sends the task to the wrong person
- Bar: 0.80 | What deadline the notes mean | a wrong date misplaces the item on the list

Direction: each case checks one free line of charter.md. Inputs are meeting notes written from the charter, with the same three attendees and the meeting on Tuesday 2026-03-03. Graders are deterministic (no model judge). Cases whose expected answer the code contradicts (owners who are not attendees, several owners) are expected to fail on the seam as it is.
