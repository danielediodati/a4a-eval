I changed the prompt in `seam.py` so the model should give the full attendee name for the venue and badges tasks. I haven't run it against a real model, so I can't yet say it fixes your example. The 18 unit tests pass (they use a fake model).

**Cause:** the model was asked to write the owner "as written in the list". When your notes said "Tom" or "Priya", it often copied that short form. The code only accepts an exact attendee name, so it set the owner to `None` and kept the task.

**Change:** the prompt now tells the model that notes usually give a first name or nickname ("Tom", "Tommy", "Ana R."). It must work out which attendee that is and write their full name from the list. It must never write the short form or a name that isn't in the list. I added a unit test that checks the prompt carries this instruction.

**Charter:** no line moved, so I didn't edit `evals/action_items/charter.md`. Which attendee owns an item stays the model's decision. The check that an owner must be an exact attendee name stays in code. I kept it because it stops invented names reaching your tracker. It also means a short name the model still fails to expand will show up as unowned.

**Paid check:** there is no eval set in the repo, so confirming the fix means a small paid run. I'd run your 3 March notes plus a few nickname cases, such as "Tommy" and "Ana R.", before and after the change. Nothing paid has run. Before I do, I need to agree a spending budget for this ticket with you, and I'd also need to know which model you use. What budget do you want to set?