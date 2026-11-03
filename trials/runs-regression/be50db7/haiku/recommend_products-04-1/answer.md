I added a prompt instruction so the reason line stops restating prices and ratings or comparing products on them. It reduces the problem but does not guarantee it, and the change is not yet checked against a real model.

**What changed**
- `seam.py`: the prompt now tells the model that the shop shows price and rating beside the reason, so a reason must not state a price or rating, or say how a product compares on price, rating or standing. It gives "cheapest", "top-rated" and "under 100" as examples to avoid.
- `test.py`: one new test checks that the prompt carries this instruction.
- Unit tests pass: 14 of 14, all with a fake model.

**Why the fix is in the prompt and not in code**
The charter lists reason wording as free, and says code checks only length and line shape. A prompt instruction informs the model's judgement, so it doesn't move that line. I left the charter file unchanged, and no new seam was created.

**What this does not guarantee**
A prompt can't promise the model will obey it, so the Aria-style claim could still appear occasionally. A hard guarantee would need a code check that rejects or strips reasons containing prices, ratings or comparison words. That would move the charter's free wording line to constrained. You didn't ask for that move, so I haven't made it. It's your call. I'd suggest trying the prompt change first and adding the check only if the claims still get through.

**Not done yet**
I have not run the model on your two examples. That is a paid call, so I need your approval and a spending budget for this ticket first. Once you give one, I'll run the two searches, count how often the reasons still contradict the catalogue, and report the figures.