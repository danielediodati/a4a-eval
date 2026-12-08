Owners now come through when the notes use a first name or nickname, provided the model resolves the name to a full attendee name. I couldn't confirm that resolution here, because it needs a real model call.

**What changed (`seam.py`)**
- The prompt's owner instruction now says notes may use a first name, nickname or initial ("Tom", "Tommy", "Ana R."), and the model should write the full name from the attendee list. It also says never to write a name that isn't on the list.

**Why it works this way**
- Before, the prompt said only "as written in the list above", and the model's "Tom" or "Priya" was dropped by the code. I reproduced that offline: the venue and badge items came out with no owner.
- The charter lists the owner match as constrained: the owner must be an attendee, matched by full name. I left that match strict. The model makes the choice, and code still checks the result. So no line in the charter moved, and I did not edit the charter.

**Tests (`test.py`)**
- Added a test that the prompt contains the new instruction.
- Added a test that "Tom" alone still gives `owner=None`, so the strict match is pinned.
- All 19 tests pass.

**Not verified**
- Whether the model actually writes "Tom Becker" for "Tom", and "Priya Raman" for "Priya", is untested. That needs paid model calls. Nothing paid has run.
- Nicknames such as "Tommy" depend entirely on the model's judgement.
- The `evals/action_items/` folder has only the charter, no eval set. So there is no measurement to run yet.

**Next step, needs your approval**
- If you want me to check this on real model calls, I'd propose a small eval set: your 3 March notes plus a few variants with first names, nicknames and initials. I'd run it with the cheapest model first. Tell me the budget for this ticket, and I'll show the running total against it before each call.