I changed the prompt so the model is told not to state prices, ratings, or standing. That reduces the problem but doesn't guarantee it, so the guarantee you asked for needs a code check that I have not made yet.

**What changed**
- `seam.py`: the prompt now includes "Do not state a product's price or rating, or how it compares with others (cheapest, top-rated, best value): the shop shows those beside each product."
- `test.py`: one new test checks that this instruction reaches the model. All 14 tests pass. They use a fake model, so no paid calls ran.
- The charter is unchanged. The new instruction is a criterion for the model's judgement, so it stays inside the charter's "wording and tone" line. No seam was created.

**What this does not guarantee**
- I have not checked the model's actual behaviour. There is no eval set for this seam, and measuring it means paid model runs. I need your approval and a spending budget before running any.
- The model can still break the instruction, so a line like "Aria, under 100" could still appear.

**Where I stopped**
The charter says code does not check reason content or accuracy. Guaranteeing that a reason never contradicts the shop's figures means code has to inspect the reason text. That moves that line, and your request doesn't name the move, so I haven't made it. Options:
1. **Recommended:** reject any reason containing a digit or a comparative word ("under", "cheapest", "top-rated", "best value"), so the product shows with an empty reason. This is conservative and cheap, but it will also drop some harmless reasons.
2. Drop only reasons that mention a figure that matches the product's own price or rating. This keeps more reasons but misses paraphrases like "top-rated".
3. Use a separate model judge to check each reason against the figures. This is more accurate but costs model calls and needs its own charter and eval.

Tell me which option to build, and whether to approve an eval budget to measure the prompt change. If you choose option 1 or 2, I will also amend the charter's accuracy line with your reason.