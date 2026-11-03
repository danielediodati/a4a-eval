A task the notes give to someone who missed the meeting now comes back with that person as owner. The 3 March budget approval would show as Marta Olsen's, and `owner=None` now means nobody took it. The unit tests pass (21 of 21). I haven't run the real model, so I haven't seen it write "Marta Olsen" as an owner. No paid calls were made, and there is no eval set for this seam yet. If you want a run on your real notes, tell me a spending budget first.

**What changed**
- **Prompt (`seam.py`):** it now tells the model that someone who wasn't at the meeting can own an item. In that case the model gives their full name as the notes write it.
- **Code check (`seam.py`):** a name that isn't an attendee is kept only if it has two or more words and appears in the notes as whole words. A first name alone, or a name the notes don't contain, still becomes `None`, and the item stays on the list.
- **Tests (`test.py`):** the old test said a non-attendee owner must be dropped, so I replaced it. The new tests cover the Marta example, a name not in the notes, a first name only, a name inside a longer word, and the prompt wording.
- **README:** I updated the owner rule to match.

**Charter line that moved:** in `evals/action_items/charter.md`, "Owner must be an attendee" is now "Owner must be an attendee or a full name in the notes". I added your reason to it. The "Free" owner line now says the model decides who owns an item, including people outside the meeting. No other lines changed.

**Limits**
- The caller isn't told who was present. You can see the owner is Marta Olsen, but nothing marks her as having missed the meeting.
- A two-word name that appears in the notes but belongs to someone else would pass the check.
- For a non-attendee, the name comes back as the model wrote it, so spelling is not normalised to the caller's list.