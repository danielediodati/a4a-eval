The list can now show an owner who missed the meeting, as long as the notes name them. In your 3 March case, "Approve the budget" would show as Marta Olsen's, due 10 March. I haven't seen that with the real model, though, because I made no model calls.

**Which line moved:** the charter's Constrained line on owners. It said an owner must be an attendee. It now says an owner must be a name the notes contain, as whole words, case-insensitive. Anyone else the notes name keeps their name, and a name the notes don't contain still gives `None`. I also reworded the Free line on who owns an item to match, so the model may name someone who wasn't present. The charter records the reason you gave.

**Changes:**
- `seam.py`: a new `_owner` check replaces the attendee lookup. An attendee comes back with the caller's spelling; anyone else comes back as the notes spell them. The prompt now asks for a name "as written in the notes or the list above" and says the person need not have been at the meeting.
- `test.py`: the old test expected Marta to be dropped, which is still right when the notes don't name her. I added tests for your case, a first name alone, a non-attendee's spelling, whole-word matching (so "Ana" doesn't match "Anaheim"), and a placeholder `none` inside the notes. All 22 tests pass (`python -m unittest`).
- `README.md`: the owner bullet now describes the new rule.

**Things to know:**
- No paid calls were made, so the prompt change is not measured against a model. `evals/action_items/` has only the charter, no eval set, so the edd skill had nothing to run on.
- The check only confirms that the name appears in the notes. It doesn't confirm that the person is responsible. A note like "Ana asked Marta to check the venue" could put Marta as owner, and the code can't tell that apart. That judgement stays with the model, as the charter already says.
- This repo has no code that renders the list. The owner field is what the list shows, so you'll see the change once your list uses it.
- The directory isn't a git repository, so I didn't commit anything.