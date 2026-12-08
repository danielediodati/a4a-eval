A task the notes give to someone who missed the meeting now shows that person as its owner. For 3 March, "Approve the budget" would come out as Marta Olsen's, due 10 March. The 20 unit tests pass, using a canned model answer for the Marta case. I haven't run a real model, so I don't know that the prompt makes it write "Marta Olsen" in practice. Nothing paid was run.

**What changed**
- **Prompt (`seam.py`):** the model is now told to write a non-attendee's name as the notes give it when the notes assign the task to them. It still writes "none" when the notes name nobody.
- **Owner check:** code still checks the owner, but the check is wider.
  - An attendee is matched as before.
  - Someone else is accepted only if their name appears in the notes, with capitalised words, so "the sales lead" doesn't count.
  - A first name or variant of an attendee (for example "Ana") is still rejected.
  - Anything else becomes no owner, and the item is kept.
- **Tests:** the old test that expected Marta to lose her name now contradicts your request, so I replaced it with new tests. They cover your Marta example, a name that isn't in the notes, a role instead of a name, and an attendee's first name.
- **README:** updated to describe the new owner rule.

**Line moved:** in `evals/action_items/charter.md`, the Constrained line "Owner must be an attendee" is now "an attendee or a person the notes name". I also adjusted two other lines to match: the Free line on who owns an item, and the deduplication note. I added your reason to the owner line.

**Not measured:** the seam has no eval set, so the move wasn't scored against the old behaviour.

**Owner field:** an owner of `None` now means the notes name nobody, so those are the items to chase. A task owned by a non-attendee isn't flagged separately; its owner is just Marta's name.

**Sending the list:** I didn't change who receives the list. Marta's name now appears on it, but sending it to her is still up to you.