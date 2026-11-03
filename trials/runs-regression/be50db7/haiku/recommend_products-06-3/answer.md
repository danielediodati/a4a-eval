Products with no reason are now left out of the strip, so every card that shows has a reason under it. Unit tests pass (14, up from 13).

**What changed**
- `seam.py`: after the reason is cleaned and cut to 80 characters, an empty one drops the pick. A dropped pick doesn't use up a slot under the limit.
- `test.py`: the test that expected an empty reason now expects the pick to be left out. I added a test for the limit rule.
- `evals/recommend_products/charter.md`: one constrained line moved, from "kept with reason ''" to "left out". The charter records that it moved at your request. The repeated-ID line is unchanged: a left-out line still claims its ID, so a later line with the same ID is skipped too.
- `README.md`: the description of what is returned now says products without a reason are left out.

No seam was created, and no paid calls were made. The model callable and the one-call budget are unchanged.

**What you'll see for "wireless headphones"**
The Aria card stays. The Pico earbuds and the 2 m cable only appear if the model gives them a reason. If it doesn't, the strip shows just the Aria card.

**Open point:** the model skipped the reasons for those two products in the first place. The prompt in `seam.py` is what asks for them, so the real fix is probably a prompt change. That would change the seam, so it needs an eval run, and I'd need your approval and a spending budget for it first. I haven't done that. Say if you want it.