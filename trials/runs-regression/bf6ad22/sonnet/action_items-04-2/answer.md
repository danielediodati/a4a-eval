I changed the prompt so the model is told to resolve short names to the full attendee name. I haven't tested it on a real model, so I don't know yet whether "Tom" now comes out as Tom Becker. The 18 unit tests pass, but they use a fake model.

**Cause.** The code only accepts an owner if it matches an attendee's full name, ignoring case and spacing. The prompt said "as written in the list above" and never mentioned that your notes use first names and nicknames. Ana came out right, probably because the model wrote her full name. For "Tom" and "Priya" the model likely wrote the short form, which the check turned into no owner. I couldn't confirm this without a model call.

**Change.** In the owner instruction in `seam.py`, the prompt now says:
- Notes usually use first names or nicknames ("Tom", "Tommy", "Ana R.").
- The model should work out who is meant and write that person's full name from the list.
- It should write "none" only when the notes don't make clear who took the task.

I added a test in `test.py` that checks the prompt carries this instruction.

**Charter.** No line moved, so I didn't amend it. The charter already leaves mapping nicknames and first names to attendees with the model. The check that the owner is an attendee, and the rule that a first name alone gives no owner, still hold in code. The model still can't assign someone who wasn't in the meeting.

**Not measured.** This seam has no eval set, so the change is unmeasured. You can ask for one if you want a score, and the `eval` skill writes it. A paid check against your 3 March notes would need a budget agreed first, and I haven't started one.

**Decision for you.** If the model still answers "Tom" after this change, the prompt can't fix it. The only other fix is code that resolves a short name to an attendee when exactly one attendee matches. That moves a line the charter holds in code ("a first name only" gives no owner), and it would take the decision from the model for those cases. I haven't done it. If you want it, say so and I'll make that move and amend the charter line with your reason.