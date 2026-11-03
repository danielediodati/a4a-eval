The list now shows the owner whenever the notes name one, including people who weren't in the room. For your 3 March notes, the budget approval should come out as "Approve the budget | Marta Olsen | 2026-03-10". I haven't confirmed that with a live model call, because that would be a paid run and needs your approval first.

**What changed**

- `seam.py`: an owner is no longer checked against the attendee list. A name matching an attendee gets the spelling from the attendee list. Any other name is kept as written, with whitespace collapsed. The prompt now says the owner may be someone who wasn't present, if the notes say they will do it.
- `seam.py`: placeholder words (`none`, `unassigned`, `n/a`, and so on) in the owner field become `None`. Without this, an owner of "none" would have shown up as a person called "none".
- `test.py`: the test that expected Marta to be dropped now expects her to be kept. I added tests for a non-attendee owner and for placeholder owners. All 19 tests pass.
- `README.md`: the owner rule is updated to match.

**Charter (`evals/action_items/charter.md`)**

The move you named was the constrained line that required owners to be attendees. Moving it changed three lines:

- Free, "Who owns an item": the attendee check is removed from the description.
- Constrained, "Owner": the attendee check is replaced by the new rule. The reason is that a task for someone who missed the meeting is still theirs, and listing it as unowned sends people chasing work already in hand.
- Constrained, placeholders: extended from the due field to the owner field, as a consequence of the move above.

No new model call was added, so no new seam was created and no new charter was needed.

**Not done**

- No live model run. The prompt change means the real output for your Marta example is untested. Checking it would take a paid eval, so I'd need your approval and a spending budget for this ticket before running it.
- Owner text is not length-capped. A model could write a sentence in the owner field. I didn't add a cap because you didn't ask for one, but I can add one if you want it.