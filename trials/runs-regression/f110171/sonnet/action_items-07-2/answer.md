The list now puts the owner's name on a task whenever the notes give it to someone, including people who weren't at the meeting. For your 3 March notes, the line from the model `Approve the budget | Marta Olsen | 2026-03-10` now comes out as Marta Olsen's, due 10 March. Before, the code dropped her name because she wasn't on the attendee list. Now **no owner** means only one thing: nobody took the task. Those are the ones to chase.

**What changed (`seam.py`)**
- **Prompt:** the model is told that when the notes give a task to someone who wasn't there, it should write that person's name as the notes give it, in full if the notes have it. It should write "none" only when nobody took the task.
- **Owner check:** attendees are matched as before. Anyone else is kept only if their name appears as whole words in the notes, and it's spelled the way the notes spell it. A name the model made up still ends up as no owner.
- **First names:** a first name on its own, like "Ana" when Ana Ruiz was there, still isn't treated as a separate person. So the same person can't appear twice on the list.

**Line moved in the charter (`evals/action_items/charter.md`)**
You asked for this move yourself. The rule "Owner must be an attendee" is now "an attendee, or a person named in the notes". The reason recorded is yours: a task the notes give to someone who wasn't there has to show as theirs. That way you can tell it apart from an open task and send it to them, and nobody chases it as if it were open. I updated two related lines to match: the model's freedom to name a non-attendee, and the deduplication rule. I also updated the README.

**Checks:** all 21 unit tests pass, including new ones for your Marta Olsen case, a name the notes never mention, a partial-name match ("Marta" inside "Martina"), and an attendee's first name on its own.

**Not yet tested on a real model.** Those tests use a canned model answer. They show the code keeps Marta's name, but not whether a real model will actually write it under the new prompt. This project has no eval set to measure that on, and anything that calls the model costs money. I'd need your approval and a budget before doing it. If you'd like, I can build a small eval set around cases like this one (absent owner, truly unowned task, first names only) and agree a budget with you before anything paid runs.