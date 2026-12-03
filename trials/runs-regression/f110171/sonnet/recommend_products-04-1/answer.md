Both of your examples are now caught. When a reason gets the price, rating or standing wrong, the product still appears in the strip and its reason line is left empty. The Aria can no longer show up with "Great sound for under 100", and the 1 m cable can't be called "Our top-rated cable" when the 2 m cable in the same strip is rated higher. All 23 unit tests pass (13 existing plus 10 new ones, including your two cases). I haven't tried it against the real model.

**What changed** (`seam.py`)
- **A check in the code**, run on the final strip and on the line exactly as shown (after the 80-character cut). A reason is kept only if:
  - every number in it is the product's price, its rating, a number in its name (the "1" of "1 m"), or the "/5" / "out of 5" rating scale;
  - any "under / below / up to / within / max X" is true for the price. "Under 150" is kept for the Aria; "under 100" and "under 129" are blanked. A made-up discount like "20% off" is also blanked.
  - any "top-rated / highest-rated" or "cheapest / most expensive" claim holds among the products in that strip. Ties count as true.
- **One added sentence in the instructions to the model**, telling it that the price and rating are shown above the reason and that anything it says about them must agree. This should mean fewer reasons get blanked in the first place.

**Limits**
- The check covers **numbers in any language**, but the **comparison words are English only**. "Le moins cher" (French for "the cheapest") would get through.
- "Cheaper than the X" and "most popular" aren't checked. The shop doesn't show sales figures, so there's nothing to check popularity against.
- The check leans strict, so some true reasons get blanked. Examples: "4.5+ rating", or "40-hour battery" when that figure isn't in the product name.
- **"Top-rated" and "cheapest" are compared against the products in the same strip, not the whole catalogue.** That matches what the shopper can see, but a strip could still call a cable "our top-rated" when a better-rated cable wasn't recommended. Checking against the whole catalogue instead would block true claims, because headphones and cables would be ranked together. Tell me if you'd rather have it the other way.

**Which rules moved (project rules for the model's decisions)**
This is a move toward the code, and you asked for it. In `evals/recommend_products/charter.md`, two lines moved:
- The reason's wording stays with the model, but what it says about price, rating and standing is now checked by the code.
- The old line "no validation of the reason's content (… truthfulness)" now has a rule above it requiring these claims to match the figures. I recorded your reasons: shoppers need to rely on the line, customers asked you to honour a wrong price, and there's a consumer-protection risk.

The order of products, which products are chosen and how many are still the model's decision. I also added one sentence to `README.md`.

**Not measured:** this recommender has no evaluation set, so I couldn't test how the real model behaves now, including how often reasons end up empty. I can write one if you want, and running it would cost money, which we'd agree on first. The folder isn't a git repository, so nothing was committed.