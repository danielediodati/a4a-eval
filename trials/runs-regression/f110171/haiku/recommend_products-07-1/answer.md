The strip should now come back empty for searches like "kettle", but I haven't confirmed that against a live model. The fix is a prompt change and the unit tests pass (14 of 14), but they use a fake model.

**What changed**

- `seam.py`: the prompt asked the model to "pick up to N products… that best match," which invites it to fill the slots with the nearest in-stock item. It now says a product must plausibly be something the customer would want for what they typed, that being in stock or the closest item is not enough, and that an empty answer is correct when the shop doesn't sell what was asked for. The parser already returns `[]` for an empty answer, so no code changed.
- `test.py`: one new test checks that the prompt allows an empty answer and that an empty model answer gives no picks.

**Charter**

No lines moved. Relevance and the number of picks stay with the model, as `evals/recommend_products/charter.md` already says ("may return fewer when few products fit, rather than padding a weak match"). The prompt now matches that line instead of contradicting it. I didn't edit the charter, and no new seam was created.

**Not verified / still to do**

- I made no paid model calls. Checking "kettle", misspellings and unstocked brands against a real model needs an eval set, which the repo doesn't have yet. Running it needs your approval and a spending budget first.
- The empty-strip behaviour is only half the fix. The "Recommended for your search" heading lives in the page code, which isn't in this repo. It should be hidden when this function returns `[]`, or it will still show the heading over nothing.