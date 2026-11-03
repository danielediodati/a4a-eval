The budget approval from your 3 March meeting now comes out as Marta Olsen's, due 2026-03-10. The 22 unit tests pass. They use a fake model, so I haven't checked how a real model behaves with the new prompt.

**What changed**
- **`seam.py`:** The prompt now tells the model to name someone who wasn't at the meeting, using their full name as the notes write it. It should write "none" only when the notes don't say whose task it is. In code, an owner who isn't an attendee is kept if that name appears in the notes, spelled as the notes spell it. So `owner=None` now means only that the notes name nobody, which is the kind of item you need to chase.
- **Names that still come out unowned:**
  - A name that isn't in the notes, so no one can be assigned work they weren't given.
  - A bare first name that belongs to an attendee, such as "Ana". It's ambiguous, so it stays as it was.
- **Duplicates:** The same task given to two different absent people stays as two items. Before, they collapsed into one unowned item.
- **Tests and README:** I rewrote the old test that expected Marta to be dropped. I added tests for your 3 March notes, for spelling, for names missing from the notes, for first names and for the prompt. The README line on owners is updated.

**Charter line moved:** In `evals/action_items/charter.md` I changed the constrained line "Owner must be an attendee" to "an attendee or a person named in the notes", and recorded your reason there. I also edited two related lines:
- The free line on who owns an item now covers absent people.
- The deduplication line now says different absent people stay separate.

I haven't moved any other line.

**Not done:** The prompt is part of the seam, so the `edd` skill would call for an eval run. There is no eval set in the project yet, and any paid run needs your approval first. If you want one, we'd agree a budget for it. A good first case would be your 3 March notes.

The list still doesn't send itself to Marta. Her name is now on it, so whatever sends it can include her.