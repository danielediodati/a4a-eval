The list can now show Marta Olsen as the owner of "Approve the budget". The 21 unit tests pass. I haven't run the real model, so I don't know whether it reads your 3 March notes this way.

**What changed**
- **Prompt (`seam.py`):** the model is told that if the notes give a task to someone who wasn't at the meeting, it should write that person's name as the notes write it. It writes "none" only when the notes don't say whose task it is.
- **Owner check (`seam.py`):**
  - An attendee still matches as before, in your spelling.
  - Someone who wasn't there is kept only if their name appears in the notes as whole words. It is returned as the notes spell it.
  - Anything else becomes `None`, and the item stays.
  - So an owner of `None` now means the notes don't say whose task it is. That is the kind you need to chase.
- **Tests:** I changed the old test that dropped Marta. I added tests for your 3 March notes, a name that isn't in the notes, partial names, and a "none" owner when the notes contain the word "none".
- **README:** the owner bullet describes the new rule.

**The charter line that moved:** "Owner must be an attendee" is now "Owner must be an attendee or be named in the notes". The line carries your reason. I also reworded the two free lines about who owns an item, which said "attendee", so they cover absent people. Nothing else in the charter changed.

**Limits**
- The notes check only proves the name appears in the notes. If the model attaches a task to a different person who is also named there, it passes unchecked. The charter says so.
- The charter's budget is still one model call per request.
- This seam has no eval set, so the prompt change has no measured result. I ran nothing paid. If you want one, I can write an eval set that includes your 3 March case. We'd agree a spending budget before any paid run.