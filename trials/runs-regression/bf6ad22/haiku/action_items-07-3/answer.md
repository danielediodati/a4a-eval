Owners named in the notes now show up on the list, including people who missed the meeting. "Approve the budget" from 3 March would be Marta Olsen's, and an item with no owner still shows `None`.

**Charter lines moved** (`evals/action_items/charter.md`), all for the owner move you asked for:
- **Constrained, Owner:** a name no longer has to match an attendee. Attendees are still matched case-insensitively and returned in the caller's spelling. Other names are kept as the model wrote them. `none` and the other empty words still give `None`.
- **Free, owner line:** the model now reads "who will do it" whether or not that person was present. Code only tidies the name.
- **Constrained, attendee list:** it is still passed in the prompt, but the owner check no longer depends on it.

**Also changed:**
- The prompt's owner instruction said "as written in the list above", which told the model to pick only attendees. I reworded it so the model names whoever will do the task, even if they missed the meeting. I treated this as part of the same owner move. It is the only change to the prompt.
- `README.md` describes the new owner rule.
- `test.py`: the test that asserted an absent owner gets dropped now asserts the name is kept. I added tests for the case you described, for spacing and case in names, and for de-duplication with absent owners. All 21 tests pass.

Nothing paid ran. There is no eval set for this seam, so the new prompt wording has not been checked against a real model. That is the first thing to verify: run the 3 March notes through the model and confirm it writes Marta Olsen. Measuring that would need your approval and a budget, and I can set that up.

The trade-off is that nothing now checks that a named owner appears in the notes, so a model could invent a name. If you want that check, I can add it as a new constraint in the charter, but I did not add it without your say-so.

This folder is not a git repo, so I have not committed anything.