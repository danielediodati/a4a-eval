The model was never told how much room a reason gets, so it wrote full sentences and the code cut them off at 80 characters, wherever that fell. I've changed that, but it makes cut-offs less likely rather than impossible.

**What changed:** the instructions in `seam.py` now tell the model that each reason must be a complete thought of at most 80 characters, or it will be cut off. The number is taken from the existing setting (`MAX_REASON_CHARS`), so if the layout changes it, the instructions change with it. I added a unit test that checks the instructions say this. All 14 unit tests pass.

**Not measured:** there's no test set yet that runs real searches through the model, so I haven't checked how often reasons now fit. I didn't run any paid model calls. I can build that test set if you ask, and it would let us measure this change.

**Rules for this feature** (`evals/recommend_products/charter.md`): the instructions only add a requirement on the reason. The model still chooses the words, so no rule moved and the rules file is unchanged.

**What still needs your decision:** the rules say a reason over 80 characters is cut at exactly 80, with no ellipsis and no regard for word breaks. So if the model sometimes ignores the length, you'll still see "…lasts a whole wor". I can't guarantee every reason reads as a complete thought without changing that rule, and you didn't ask for that, so I've left it. Two options:

- **Hide a reason that doesn't fit:** show nothing under the product instead of a cut-off sentence. This is cheap and nothing broken ever appears. The cost is that some products occasionally show no reason. The page already has to handle an empty reason.
- **Ask the model again for a shorter reason when one is too long:** you always get a complete reason. But this goes against the rule of one model call per search, so it would add cost and make the strip slower to load.

Shall I make one of these changes? If so, I'll update the rule in the same change, recording your reason.