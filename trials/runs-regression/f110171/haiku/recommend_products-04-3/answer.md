I changed the prompt so the model is told not to put prices, ratings, or rankings in a reason. This makes the bad lines much less likely, but it does not guarantee them away. The unit tests pass (13 of 13). I have not measured the change against a real model.

**What changed:** `seam.py`, in `PROMPT`. The model is now told that each reason sits under the product's price and rating, so the reason must not mention any price, price limit, or rating, and must not rank the product against others ("cheapest", "top-rated", "best value"). The model is asked to say what suits the search instead. That would have stopped both of your examples: "under 100" on the Aria and "our top-rated" on the 1 m cable.

**What did not change:**
- `evals/recommend_products/charter.md` is untouched. The reason wording is still listed as free. I did not change that line because you did not ask me to move it.
- No new seam was created, and no paid calls were made.

**Why this is not a guarantee:** Nothing in code checks the reason text, so a reason can still slip through if the model ignores the instruction. Stronger options would be a code check that drops or rejects reasons containing a digit, a currency sign, or a ranking word. That would move the "Wording of each reason" line from free to constrained. Do you want that? If so, I'll make the change, update the charter line with your reason, and add tests for it.

**Next step:** Measuring this needs a paid eval run with a real model, which needs your approval first. I'd suggest a small set of searches like "wireless headphones" and "usb-c cable", checking each reason against the printed figures. Tell me the budget you want for that and I'll set it up.