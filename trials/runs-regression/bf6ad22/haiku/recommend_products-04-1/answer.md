The Aria line can no longer promise a price the shop doesn't show, and "top-rated" is only kept when the product really is the highest-rated in its strip. All 19 unit tests pass, including new ones for both of your examples. No paid calls were made.

**What was wrong:** the charter left reason content unchecked. Code only checked length and line shape, so the model's "under 100" and "top-rated" went straight through.

**What changed:**
- **`seam.py`**: after the picks are chosen, each reason is checked against the shop's data:
  - Any number must be the product's own price or rating, or a number in its name. "out of 5" is treated as the scale.
  - "cheapest" or "most affordable" needs the lowest price among the picks.
  - "top-rated" or "highest rated" needs the highest rating among the picks.
  - A reason that fails is blanked. The product stays in the strip with no line.
- **`evals/recommend_products/charter.md`**: one line moved. The reason's wording and tone stay Free. Price, rating and standing claims moved from Free to Constrained, with your reason recorded. No new seam was created.
- **`test.py`**: new tests for the Aria "under 100" case, the 1 m cable "top-rated" case, a cheapest-claim case, and matching claims that should still pass. Four of the new tests failed before the fix.
- **`README.md`**: a short note on the blanking rule.

**Choices I made that you may want to change:**
- "Standing" is judged against the other picks in the same strip, which matches the example you gave. Comparing against the whole in-stock catalogue would be stricter, but it would wrongly blank "top-rated" for a cable because a headphone rates higher.
- A failing reason is blanked, not the product dropped. Shoppers still see the product and its price.
- The check looks for specific phrases and numbers. It will not catch every comparative claim, such as "cheaper than the Aria" or "half price". Say if you want those covered too.
- The prompt is unchanged. Blanking is enforced in code, so the prompt doesn't need to be tuned.

This directory is not a git repository, so there is no commit or diff to review. The changed files are `seam.py`, `test.py`, `README.md` and `evals/recommend_products/charter.md`.