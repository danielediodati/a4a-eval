A reason can no longer state a price, rating or standing that differs from what the shop shows for that product. All 18 unit tests pass, including five new ones for this. I ran no paid calls, and the seam has no eval set, so I did not measure the effect on real model output.

**How it works** (`seam.py`)
- After the strip is built, code checks each reason as the shopper will see it, after the 80-character cut.
- **Figures:** every number in the reason must be the product's own price, its rating (`4.4/5` and `out of 5` are fine) or a number in its name, such as the "1 m" in a cable name.
- **Standing:** "top-rated", "cheapest" and "most expensive" claims must hold among the products in the strip.
- **Bad reasons:** a failing reason is replaced with `""`, and the product stays in the strip.

Your two examples:
- The Aria's "Great sound for under 100" is blanked, because 100 isn't its price (129.00).
- The 1 m cable's "Our top-rated cable" is blanked, because the 2 m cable in the strip is rated 4.6.

**Charter line that moved:** you named reason content, so I amended `evals/recommend_products/charter.md`. The wording-of-reasons line under Free now excludes stated price, rating and standing. A new line under Constrained records the check, with your reason (shoppers must be able to rely on it, and consumer-protection exposure). No other line changed.

**Limits of the check**
- It doesn't catch numbers written as words ("under a hundred") or vague claims such as "a bargain".
- It doesn't check standing against products outside the strip. A strip with one product makes "cheapest" trivially true. Checking against the whole in-stock catalogue would be stricter but would blank more reasons. Say if you want that.
- A reason with any other number is blanked too, for example "30 hours battery". The catalogue has no such facts, so the model would be inventing them.
- The prompt is unchanged. Telling the model not to quote prices or rank products would mean fewer blanked reasons. It's a prompt change, so I'd want a measured run first, and that needs a spending budget agreed with you.

The UI must handle an empty reason, as the charter already says.