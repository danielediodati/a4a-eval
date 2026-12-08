The list now shows Marta Olsen as the owner of the budget approval whenever the notes name her, including when she wasn't in the room. Unowned tasks still show no owner, so the two kinds can be told apart from the list alone. The 20 unit tests pass. I made no paid calls.

**Which line moved.** The charter's owner line was constrained to the attendee list. I moved it, as you asked, to: an owner is an attendee, or a name that appears in the notes as whole words. The free line "which attendee owns an item" is now "who owns an item", whether or not they were present. Both charter lines carry the reason you gave, and the README matches.

**Changes**
- `seam.py`: a new `_owner` check accepts attendees, plus any name the notes contain as whole words. Placeholders such as `none` still give no owner, even when the notes contain the word "none". The prompt now tells the model the owner may be someone named in the notes who wasn't present.
- `test.py`: the old test asserted that a non-attendee owner is dropped, which is the behaviour you asked to change. I replaced it with the Marta case using your meeting notes, plus tests that an invented name is still dropped and that placeholders stay empty.
- `evals/action_items/charter.md` and `README.md`: updated to match.

**Choices you may want to redirect**
- I didn't accept any name the model gives. Without the notes check, the model could invent people and assign them tasks. The check keeps your "whenever the notes say so" condition.
- Matching is exact on whole words. A full name the notes give but the model shortens (say "Marta" for "Marta Olsen") becomes no owner. A first name works only if it is a whole word in the notes.

**Not verified.** The tests use a fake model. I haven't checked that the real model writes "Marta Olsen" for this prompt. Doing so needs an eval run, which needs your approval and a budget for the ticket. There is no eval set for this seam yet, so I'd propose a small set first.