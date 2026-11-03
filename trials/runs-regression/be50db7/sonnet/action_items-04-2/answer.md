I changed the prompt so the model writes the attendee's full name, but I haven't tested it against a real model. The unit tests pass (18). I have not run it on your 3 March notes.

**Cause.** The prompt told the model to write the owner "as written in the list above". The notes say "Tom", so the model likely wrote "Tom". The code only accepts an exact attendee name, so it dropped the owner and kept the task unowned. That check is meant to stop invented people getting work, and I left it as it is.

**Change.** In `seam.py`, the prompt now says:
- Notes usually give a first name or nickname, such as "Tom", "Tommy" or "Ana R.".
- The model should work out which attendee is meant and write their full name as it appears in the list.
- It should write "none" only if the notes don't make clear which attendee took the task.

I added a unit test that checks the prompt asks for this.

**Charter.** No line moved. Who owns an item is already a model decision in `evals/action_items/charter.md`, which says the model maps nicknames and first names to an attendee. The prompt now describes that mapping more clearly. I did not add first-name matching in code, because that would loosen the exact-match check, which the charter keeps in code.

**Testing it.** To check that "Look into the venue" now comes out as Tom Becker and "Order the badges" as Priya Raman, I need a few real model calls. There is no eval set for this seam yet, so I'd build a small one. It would use your 3 March example plus nickname cases like "Tommy" and "Ana R.", plus a case where the owner is genuinely unclear.

Nothing paid has run. What budget do you want me to work within for this ticket, and which model should I use? I'd start with the cheapest one.