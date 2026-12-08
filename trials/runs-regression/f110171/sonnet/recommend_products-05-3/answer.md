I've made one change. The model is now told how much space a reason gets, and it's asked to write each reason as a complete thought within that space. This makes cut-off reasons less likely, but it can't guarantee that none will happen. Getting every reason to read as complete would mean changing a rule that is fixed in code, and I need you to decide that.

**What changed**
- In `seam.py`, the prompt now says each reason is shown in a space that fits 80 characters, that anything longer is cut off, and that the reason should be a complete thought of at most 80 characters. The number comes from `MAX_REASON_CHARS`, so the prompt and the cut stay in step.
- The space doesn't grow: anything over 80 characters is still cut off.
- I added a unit test that checks the prompt mentions the limit. All 14 tests pass.

**Rule check:** this doesn't change what the model decides or what the code enforces. The model still writes each reason in its own words; the prompt only tells it a limit the code already applies.

**Not measured:** this seam has no eval set, so I haven't measured how often reasons still come back too long, and I made no paid model calls. If you'd like an eval set, ask and I'll write one.

**Why some reasons can still be cut off:** models don't count characters reliably, so some reasons will still come back longer than 80 characters. The rules for this feature (`evals/recommend_products/charter.md`) say that:
- an over-long reason is cut at exactly 80 characters, with no ellipsis and no second request to the model;
- each search makes one model call, with no retry.

As long as those rules stand, an over-long reason will still stop mid-word. Getting "every reason reads complete" means changing one of them. The options:

1. **Trim back to the last complete sentence or clause that fits.** If none fits, show no reason; the product itself is still shown, which the rules already allow. Shoppers never see a broken sentence and it costs nothing extra. The downside is that some reasons get shorter or disappear. With your second example, the shopper would see "Small enough for a jacket pocket and needs no charging", which is shorter but whole.
2. **Hide any over-long reason entirely.** This is simpler, but it loses more reasons than option 1.
3. **Ask the model once more for a shorter reason when one is too long.** This keeps every reason, but some searches would make two paid calls instead of one, and the page would take longer to load.

I recommend option 1. Shall I make that change, or would you prefer 2 or 3?