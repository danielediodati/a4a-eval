The list can now show Marta Olsen as the owner of the budget approval when the notes name her, even though she wasn't at the meeting. The 20 unit tests pass (17 before, plus 3 new ones). I made no model calls, so nothing has been run against a real model yet.

**What changed**

- **`seam.py`**: an owner is kept if they're an attendee, or if the notes contain their name as a whole word. A name the notes never mention is still dropped, so the model can't invent an owner. Placeholders such as "none" still give no owner, even if the word appears in the notes. The prompt now tells the model the owner may not have been at the meeting.
- **`evals/action_items/charter.md`**: I moved one constrained line, "owner must match an attendee", and amended the matching Free line. Both carry your reason. This was the only line moved, and no new seam was created.
- **`README.md`**: updated the owner bullet to match.
- **`test.py`**: the old test asserted that a non-attendee is dropped, which is now wrong for named people. It now checks that Marta is kept when the 3 March notes name her. I also added tests for a partial name ("Mar" must not match "Marta") and for "none" appearing in the notes.

**Choices you may want to change**

- I kept a check rather than dropping the owner constraint entirely. "Named in the notes" is the minimum that lets Marta through without letting the model invent names. If you want any name accepted, that's a one-line change, but it's a bigger loosening than you asked for.
- The owner-line wording in the prompt is new, and it hasn't been measured. There's no eval set for this seam (`evals/action_items/` only has the charter), so I haven't run a model on the 3 March notes. Checking it would be a paid run, so I'd agree a budget with you first.