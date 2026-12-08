Owners named in the notes now come through, including people who weren't at the meeting. For your 3 March notes, "Approve the budget" would show as Marta Olsen's, due 10 March, instead of unowned.

**What changed**
- `seam.py`: the owner is no longer dropped when it isn't on the attendee list. Placeholders such as "none", "tbd" or "unassigned" still make the item unowned. A name that matches an attendee is still spelled the way the attendee list spells it. The prompt now asks for the owner as the notes give it, even if they were absent.
- `test.py`: I replaced the test that expected absent owners to be dropped. The new tests cover an absent owner being kept, its spelling being kept, and placeholders becoming `None`. All 19 tests pass.
- `README.md`: updated to match the new owner rule.

**Charter line that moved:** `evals/action_items/charter.md`. The owner rule was constrained, and it moved because you named it. I amended two lines in the charter: the Free line about who owns an item, and the Constrained owner-must-be-an-attendee line. Each records your reason. I didn't change any other charter line.

**Seam status:** no new seam was created.

**Not done**
- I didn't run any paid calls. The seam has no eval set, so nothing measures how well a real model picks up absent owners. The tests use canned model output only.
- The repo has no list renderer, so the output is the `ActionItem` owner field. If you want the list to mark when an owner was absent, that needs the attendee list passed to the rendering step. Say if you want that.
- The project isn't a git repo, so I didn't commit anything.