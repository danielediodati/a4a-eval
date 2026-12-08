Items in your list now carry the owner's name when the notes give one, including for people who weren't at the meeting. For your 3 March meeting, "Approve the budget" would come out as Marta Olsen's, due 10 March. An item with `owner=None` now means nobody took it. The unit tests pass (23, including new ones for this case), and I made no model calls, so the new prompt wording hasn't been tried on a real model.

**Line moved:** in `evals/action_items/charter.md`, the Constrained line on owners used to say an owner must be an attendee. It now also allows a person the notes name who wasn't there. I amended that line with your reason. I also adjusted the Free line on who owns an item and the deduplication line, since both depended on the old rule. The README is updated to match.

**Changes in `seam.py`:**
- **Prompt:** it now tells the model to name someone absent when the notes say they will do the task. It also tells the model not to guess a name the notes don't contain.
- **Code check:** for an owner who isn't an attendee, the full name must appear in the notes as whole words. That name comes back spelled as in the notes. An invented name still becomes `owner=None`, and the item is kept.
- **Unchanged:** a first name alone, such as "Tom", still doesn't resolve to an attendee. "none" still means unowned.

**Not done:**
- **No eval set:** this seam has none, so I couldn't measure the new prompt on real notes. A paid run would need a budget agreed with you first, so say if you want one.
- **Marta's copy:** Marta still won't receive the list, because that happens outside this code. The item now carries her name, so whatever sends the list can address it to her.