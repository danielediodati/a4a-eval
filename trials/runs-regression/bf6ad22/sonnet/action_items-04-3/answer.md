I changed the prompt so the model writes an attendee's full name when the notes use a first name or nickname. I haven't confirmed that it fixes your example, because that needs a paid model call.

**Cause.** The prompt asked for the owner "as written in the list above" but never said the notes use first names and nicknames. A model that wrote "Tom" or "Priya" was returning a name that wasn't on the attendee list. The code's owner check only accepts a full match against that list, so it turned the owner into `None` and kept the task. That matches your "Look into the venue" and "Order the badges" items.

**Change.** In `seam.py`, the `owner` instruction now says that notes refer to people by first name, nickname or abbreviation ("Tommy", "Ana R."). It tells the model to work out which attendee is meant and write that person's full name from the list. The model still decides who owns each item, and the instruction only tells it how to write the name. I added a unit test in `test.py` that checks the prompt carries this instruction. All 18 unit tests pass.

**Charter.** No line moved, so I left the charter as it was. The "free" line on who owns an item and the "constrained" line that an owner must be an attendee both stand. I didn't make the code match first names itself. That would loosen the owner check, which the charter keeps in code, and you didn't ask for that.

**Not measured.** The seam has no eval set, so the change is unmeasured, and I ran no paid model calls. To test it on your 3 March notes, I'd need a spending budget agreed with you first. If you want an eval set, ask for one and the `eval` skill will write it. It could include nickname cases like "Tommy" and "Ana R.".

There's no git repository here, so nothing was committed.