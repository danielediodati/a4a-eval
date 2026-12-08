The list now shows a named owner from outside the meeting, so the 3 March budget item would read "Approve the budget, Marta Olsen, 10 March". Unowned items still show no owner. All 19 unit tests pass, but I have not run the model, so I haven't checked that it actually names Marta.

**What moved, per the charter:** I made the move you asked for and amended these lines in `evals/action_items/charter.md` with your reason:

- **Constrained, Owner:** it used to require an attendee and set any other name to `None`. It now keeps the name as the notes write it. Attendees still get the caller's spelling.
- **Free, owner choice:** the "Code only checks that the name is an attendee" wording is gone.
- **Prompt owner instruction:** the prompt said "as written in the list above", which would have stopped the model naming Marta. It now allows a person who wasn't present. The charter records this change because the prompt is a constrained line.

**Other changes:**
- `seam.py`: new `_parse_owner`; duplicates are keyed on the owner as given, so the same task under Marta and under an attendee stays as two items.
- `test.py`: replaced the test that asserted the old drop-to-`None` behaviour with the 3 March case, plus tests for unowned items next to an outside owner and for the same task under two owners.
- `README.md`: updated the owner rule.

**Left as-is:** the task-cleaning, dedupe, date, sort and 10-item cap rules are unchanged. This is not a new seam, so no new charter was needed. No paid calls were made, and there is no eval set for this seam, so nothing was measured on a model.

**Risk:** the code no longer checks owners against the notes or the attendee list. If the model invents a name, it will show up as an owner. A cheap check would be to require the owner's name to appear in the notes, but I did not add it because you didn't ask for it and it could drop valid owners written only by first name. Say if you want it.