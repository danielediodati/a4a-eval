I changed the prompt so the model should now return full names for owners. I haven't tested it against a real model, so I don't know yet whether your venue and badges examples come out right.

**Cause:** the model was probably answering "Tom" or "Priya". `seam.py` accepts only an exact match with the full name in the attendee list. Anything else becomes "no owner", but the item stays, which is why you got the two tasks without owners. The prompt never told the model that first names and nicknames refer to the people present, or that it should answer with the full name.

**Change:** the `owner` instruction in the prompt in `seam.py` now says three things:
- Notes often use a first name, nickname or initial ("Tom", "Tommy", "Ana R.").
- When such a mention clearly points to one person present, the model writes that person's full name from the list.
- It writes "none" only when the notes don't make clear which attendee took the task.

The 18 unit tests pass, including a new one that checks the prompt carries this guidance. They use a fake model, so they don't show whether a real model now picks the right owner.

**No line moved:** this stays inside the decision the charter already gives the model, so I didn't touch `charter.md`. The exact-match check is unchanged, so an invented or ambiguous name still ends up as no owner rather than a guess.

**Not done yet:**
- **Real-model check:** it needs paid calls, and there's no eval set for this seam yet. Before I run anything, tell me a spending budget for this ticket. A small run would be your 3 March notes, a "Tommy" variant and an "Ana R." variant, on the cheapest model first.
- **Fallback:** if the prompt alone doesn't fix it, the other option is to loosen the code check. For example, it could accept a first name that matches exactly one attendee. That would move the charter's "owner must be an attendee, exact match" line, so I won't do it unless you ask for it.