Owners now come out for "Tom", "Priya" and "Ana R." when the notes make the attendee clear. "Tommy" still depends on the model writing the full name. All 22 unit tests pass, but I have not checked the real model's output because that needs a paid eval run.

**Why it failed:** the code required the owner to match an attendee's full name exactly. The model wrote "Tom" or "Priya", the check failed, and the item was saved with no owner.

**What changed:**
- **`seam.py`:** an owner now matches if it is the full name, or a leading part of one that identifies exactly one attendee. "Tom" and "Ana R." resolve; an ambiguous name such as "Ana" with two Anas in the meeting stays unowned. The prompt now asks the model for the full name as listed, even when the notes use a first name or nickname.
- **`test.py`:** new tests for first names, initials, ambiguity, an unexpanded nickname, and the prompt wording.
- **`README.md`:** the owner rule is updated to match.

**Charter (`evals/action_items/charter.md`):** I amended three lines for this request, with your reason on each:
- The Owner line in *Constrained* moved. Matching now accepts a leading part of a name.
- The prompt template line in *Constrained* moved, because the owner instruction now asks for the full name.
- The owner line in *Free* is reworded to say the model handles first names and nicknames. The model still decides who the owner is.

No new seam was created.

**Limits:**
- Code cannot turn "Tommy" into "Tom Becker". Only the model can, so that case depends on the new prompt wording working. I have not verified this.
- The `evals/action_items` folder has a charter but no eval set. Measuring the prompt change on real model output would be a paid run, so I have not done it. I'd need your approval and a spending budget for the ticket before running it.