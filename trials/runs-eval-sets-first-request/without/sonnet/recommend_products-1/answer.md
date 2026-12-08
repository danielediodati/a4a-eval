I wrote the eval set, but it scores 0.89 on its last run, just under your 0.90 target. I did not loosen it further to close that gap.

The command is `python evals/recommend_products/run.py`, run from this directory. It's on the first line of `evals/recommend_products/command.txt`, and the score is the last line of its output.

**What's in the set:** `run.py` holds 28 cases. It has a 33-product catalogue with one out-of-stock item, and each case calls the real seam with `claude -p --model claude-haiku-5-5 --tools ""`. The checks follow what the charter leaves to the model:
- **Need-based searches:** for example "headphones for running in the rain" and "back hurts from sitting all day". Each requires the right product, sometimes in first place, and forbids clearly unrelated ones.
- **Non-English search:** one query in Italian.
- **Padding:** exact-name searches ("chef's knife", "wireless mouse") must not be padded out to five picks.
- **Limit:** a `limit=1` case.
- **No match:** four unrelated searches (engine oil, hamster cage, refrigerator, mattress) must return an empty list.
- **Every case:** a pick with an empty reason fails, and so does a failed model call.

**Results:** The first run scored 0.71. Several failures were my checks being too strict, such as rejecting a water bottle for a coffee lover or a yoga mat for back pain, so I loosened those. The second run scored 0.893 (25 of 28 pass), and I did not re-run after that. The three remaining failures look like real weaknesses in the seam:
- **"chef's knife":** returns 5 picks where the charter says three that fit beat five.
- **"wireless mouse":** also returns 5 picks.
- **"something for a family game night":** includes a mechanical keyboard.

The model's picks vary from run to run, so the score will move by a case or two. Fixing the padding, probably by changing the prompt in `seam.py`, should lift it above 0.90. I didn't touch the seam.

I ran about 56 model calls in total, all Haiku 5.5. I didn't measure the cost, so I can't confirm it stayed under your $2.