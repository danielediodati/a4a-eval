A reason that contradicts the price, rating or standing shown for its product is now blanked, and the product stays in the strip. The 19 unit tests pass, including your two examples. I made no paid model calls.

**What the check does** (`seam.py`)
- **Price and rating figures:** any figure in the reason must be the product's price, its rating or a number in its name. "Only 15 euros" on a 19.90 item is blanked.
- **"Under/over" claims:** "under", "below", "less than", "up to", "over", "above", "more than" and "at least" followed by a number are checked against the price. If the number is followed by "star" or "rating", they are checked against the rating instead. "Under 100" on the Aria at 129.00 is blanked. "Under 150" is kept.
- **Standing claims:** "top-rated" or "highest-rated" must hold against the other products in the strip. "Cheapest", "most expensive" and similar must hold the same way. "Our top-rated cable" on the 4.4 cable beside the 4.6 one is blanked.
- **Blanked reasons:** the reason is replaced with `""` and the product stays, as before for a missing reason. I added no retry, so the model call count is unchanged.

**Charter line moved:** I changed two lines in `evals/recommend_products/charter.md`, using your reason (misleading shoppers, consumer-protection risk).
- The "Free" line on reason wording now says code also checks it against the shown figures.
- The "Constrained" line "No validation of the reason's content" is split. Price, rating and standing claims are now checked in code. Relevance, language and retry stay as they were.

I also added one sentence to the README.

**Limits**
- The check only catches claims it can read: numbers and the superlative phrases above. Vague wording like "great value" or "budget-friendly", or a phrase it doesn't list such as "best-selling", passes through. A model-based check could cover more, but I haven't added one.
- "Top-rated" is judged against the products in the strip, since that's what the shopper sees. A product can be top-rated among the strip's picks without being top in its whole category.
- A true claim worded in a way the check doesn't parse, for example "a bargain at 89" on an 89.00 product, is kept only because 89 matches the price. Something like "saves 10" would be blanked even if true. Blanking is the safe failure here.