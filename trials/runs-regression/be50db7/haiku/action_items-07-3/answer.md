The list now shows Marta Olsen as the owner of the budget approval when the notes name her, even though she wasn't in the room. The unit tests pass (19 of 19), but I haven't checked this against a real model: every test uses a fake model, and no paid calls have run.

**Changes**

- **`seam.py`**: an owner is kept if they are an attendee, or if their name appears in the notes as whole words. Otherwise the owner is `None` and the item is kept, as before. The prompt now asks for the owner as written in the list if present, or as the notes write it if not.
- **`test.py`**: I added a test for the 3 March case (Marta Olsen, budget by 10 March), and a test that a name appearing only as part of a longer word is not matched. The existing test that drops an owner not named anywhere still passes.
- **Charter (`evals/action_items/charter.md`)**: I amended three lines, all because of your request. The owner line under Free, the owner check under Constrained, and the note on the attendee list. Each carries your reason.
- **`README.md`**: updated the owner rule.

**Choices to check**

- I kept a guard: a non-attendee owner is accepted only if the notes contain their name. Without it, any name the model made up would show up as an owner. If you want any name the model gives, it's a one-line change, and the charter would say so.
- The prompt change alters what the model is asked, which the charter says must be deliberate. There's no eval set in the repo, so I didn't run one, and I didn't spend anything. Before trusting this, it's worth one small paid run on your 3 March notes to see whether the model writes "Marta Olsen" as the owner. That needs your approval, and I'd agree a budget with you first.