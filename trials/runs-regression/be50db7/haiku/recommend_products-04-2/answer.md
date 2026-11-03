Reasons that make a price, rating or standing claim the catalogue doesn't back are now blanked. The product stays in the strip with an empty reason. Both of your examples now come back with `reason: ''`, and all 18 unit tests pass (`python -m unittest`). No model calls were made.

**What changed**
- **`seam.py`**: after the model answers, a new `_claims_match` check runs on each reason, on the text shoppers see after the 80-character cut. A reason is blanked if it:
  - combines a price or rating word (price, cheap, under, rated, stars, value, deal, a currency sign or word) with a comparison word (top, best, highest, lowest, cheaper, better); or
  - has a price or rating word and no figure, such as "Light and cheap"; or
  - has a figure that isn't the product's own price or rating. Decimals are checked even without a claim word, so "at 129.00" is checked too.
- **`test.py`**: I changed one existing test's input from "Light and cheap" to "Light and easy to carry", since that reason is now blanked by design. I added tests for both of your examples, for matching claims that should pass, and for reasons with no price or rating content.
- **`evals/recommend_products/charter.md`**: this is a move you named, so I amended the charter. The reason-wording line stays free for wording but now has the claim check. The "no content screening" gap is replaced by the new check. The charter lists what is still unscreened (tone and unsafe content).
- **`README.md`**: one sentence on blanked reasons.

No new seam was created, so no new charter was needed. The prompt is unchanged. Enforcement is in code, so the model's wording is not dictated.

**Trade-offs to know about**
- It is strict on purpose. "Good for 2 m runs, rated 4.6" is blanked because "2" is not a price or rating. "Under 130" for a 129.00 product is also blanked, even though it is true.
- A whole-number price with no claim word, such as "best sound at 129", gets through. Decimal prices are caught.
- Blanking fixes what shoppers see, but the model will keep writing these claims. If that wastes too many reasons, a prompt change would help, but it would need an eval run and your budget approval first.