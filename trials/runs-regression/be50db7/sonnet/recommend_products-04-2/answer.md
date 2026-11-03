I added a check in code, so a reason that disagrees with the figures shown for its product is now replaced by an empty one. I've tested the check, but the full suite is unconfirmed after my last edit, and the check doesn't cover every possible claim.

The Aria's "Great sound for under 100" is dropped because 129.00 isn't under 100, and the Aria stays in the strip. The 1 m cable's "Our top-rated cable" is dropped because the 2 m cable in the strip is rated 4.6. The 2 m cable keeps the same line.

## What the check does
It runs on the reason as the shopper sees it, after the 80-character cut. It changes `seam.py`, and the tests are in `test.py`.
- **Numbers:** a number must be the product's price or rating, or appear in its name (the "1 m" in "USB-C cable 1 m"). It can also be the limit in a bound that holds, such as "under 150" for 129.00.
- **Ratings:** a number counts as a rating when it's marked as stars, "/5" or "rated".
- **Standing:** "top-rated", "cheapest", "most expensive" and close forms must hold against the other products in the strip.

## Test status
The first run passed 20 of 21 tests. The one failure was a mistake in my new cut-off test, because the cut fell inside the word "under". I fixed the test, but a permission denial then blocked Bash for the rest of the session. **I haven't re-run the suite since that fix.** Please run `python -m unittest` from the project folder.

## What it doesn't catch
- Only recognised forms of claim are checked. Number words ("under a hundred") and "cheaper than the others" get through.
- A true figure written differently is dropped. "20" for a 19.90 product loses its reason, which errs on the safe side.
- "Top-rated" is judged against the strip, not the whole catalogue. A single-product strip can therefore call its one item top-rated. I chose the strip because it's what shoppers can compare. Using the catalogue would blank valid claims like "top-rated cable".

## Charter changes
This request moved two lines, using your reason (reasons promised prices and standings the shop didn't show):
- **Free:** the reason-wording line now says price, rating and standing claims are not free.
- **Constrained:** I added a line for the check. A failing reason becomes `""`, with no retry and no second model call.

I left the other lines alone, including "one call, no validation pass". No new seam was created, and the README has a one-sentence update.

## Prompt hint
I didn't touch the prompt. A hint telling the model to only state figures from the list would blank fewer reasons. But a prompt change should be measured on the seam, and `evals/recommend_products/` has a charter but no cases. Measuring would mean paid model calls, and I'd agree a budget with you before making any.