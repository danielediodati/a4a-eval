I changed the prompt so the model writes the owner's full name. I haven't tried it against a real model, so I don't know yet whether it fixes your example.

**Cause.** The code only accepts an owner that exactly matches a name on the attendee list. The prompt asked for the name "as written in the list" but never told the model that the notes will say "Tom" or "Tommy". When the model wrote "Tom", the code treated it as unknown and dropped the owner. The item was kept, which is why you got all three tasks back with two unowned.

**Change (`seam.py`, prompt only).** The owner line now asks for the person's full name as it appears in the list. It tells the model that the notes usually give a first name, nickname or initial ("Tom", "Tommy", "Ana R."), and that it should work out which attendee that is. It should write "none" only if nobody took the task or it can't tell who did. I added a unit test (`test.py`) that checks the prompt contains these instructions. All 18 tests pass.

**Charter.** No line moved. Working out who "Tommy" is stays with the model, which the charter lists as free. The check that an owner must be an attendee stays exactly as strict, so a name the model gets wrong still comes out as no owner rather than an invented one. I did not make the code match first names itself, because that would loosen a constrained line, and you didn't ask for that. If you'd rather have that safety net, say so and I'll move the line and amend the charter with your reason.

**Not measured.**
- The seam has no eval set, so this change is unmeasured.
- Running your 3 March notes through a real model would be a paid call. I haven't made one, and we haven't agreed a spending budget.
- If you want to check it, give me a budget and a model. One call on that example costs very little.