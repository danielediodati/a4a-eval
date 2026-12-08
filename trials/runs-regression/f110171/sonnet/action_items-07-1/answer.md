The follow-up list now shows owners who weren't in the meeting. For your 3 March notes, "Approve the budget", due 10 March, would come out as Marta Olsen's. A blank owner now only means the notes give nobody for that task, so those are the ones left for you to chase.

**What changed**
- **Instructions to the model** (`seam.py`): the model is told that an owner can be someone who wasn't present, if the notes say the task is theirs. It should write their name as it appears in the notes, in full when the notes give it in full. It still decides on its own who owns each task.
- **The code's check on the owner** (`seam.py`, `_named_in_notes`): before, an owner was kept only if they were on the attendee list. Now the code also accepts a name that appears word for word in the notes with each word capitalised, and returns it spelled as the notes spell it. This still stops the model making up a name: an owner who isn't on the list and isn't in the notes is dropped and the task shows with no owner, as before. These are also turned down:
  - "she" and other pronouns
  - "finance" or "the sales lead", which aren't names
  - "Ana" alone, which is only part of an attendee's name
  - spellings that don't match the notes

**Rule change you asked for:** the project's rules file for this feature (`evals/action_items/charter.md`) had the line "Owner must be an attendee". It now reads "Owner must be an attendee or a person named in the notes", and the reason you gave is recorded beside it. I also updated the matching line about what the model decides, and the README.

**Checks:** the unit tests pass (20 of 20, all free, run locally). The test that expected Marta to be dropped now uses your 3 March example. I also added tests for the names that should be turned down, and for a name that doesn't appear in the notes. There's no set of test cases for running the real model on this feature, so this change hasn't been measured against it, and nothing paid ran. If you want one, ask and I'll write it.

**Limits:**
- An absent owner gets a name only when the notes write that name. If your notes said just "Marta from finance", the owner would be "Marta".
- The list doesn't mark which owners were missing from the meeting. You can tell by comparing against the attendee list. I could add a flag for that if it would help you know whom to send the list to.