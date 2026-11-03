Owners who weren't at the meeting now show up on the list when the notes name them in full. Marta Olsen's budget approval would come out as hers, not unowned. I could not run the unit tests, because the shell command was denied. I checked the code by reading it, so please run `python -m unittest` in the project folder before relying on it.

**What changed**

- **`seam.py`**: an owner who matches an attendee is kept as before. Any other owner is kept if the notes name them in full, as whole words, two or more words long. Otherwise the owner is `None` and the item stays. The prompt now asks for the owner's full name as the notes write it, and allows someone who wasn't at the meeting.
- **`test.py`**: the old "not in the meeting" test is renamed for the case it still covers (a name the notes don't mention). New tests cover a name the notes do give, a first name alone, a partial name, and the word "none" appearing in the notes.
- **`README.md`**: the owner rule is updated.

**Charter moves** (you named this move, so I made it)

- Constrained, owner line: the rule that an owner must be an attendee is replaced by the rule above. The reason you gave is recorded on the line.
- Free, the line "which attendee owns an item" becomes "which person owns an item", so the model is no longer limited to the attendee list.

**Choices I made that you may want to change**

- A first name alone still gives `None`, for every person. That keeps "Marta" from being matched to the wrong Marta. The cost is that the model has to write "Marta Olsen" in full to get the owner shown. If it writes "Marta", the item comes out unowned again, which is the failure you described.
- A non-attendee's name comes back as the model wrote it, not as the notes spell it. For attendees, the caller's spelling is still used.

**Not done**

- **No paid calls.** `evals/action_items/` contains only the charter, so there is no eval set and nothing has been measured against a real model. The owner rule and the prompt wording are untested with real output. Measuring that would be a paid run, and I'd need you to agree a budget first.
- **No new seam.** The model call already belongs to the `action_items` seam, so there is no new charter.
- **The list itself.** This repo produces the owner field but has no code that draws the follow-up list. The list is built elsewhere, and I could not see it, so please check that it shows the owner name when one is present.