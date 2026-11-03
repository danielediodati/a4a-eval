The strip should now come back empty for "kettle", but I have not confirmed that against the real model. Unit tests pass (15 of 15), and the model behaviour is unverified.

**What was wrong:** the prompt said "Pick up to 5 products… that best match the search", which pushes the model to fill the strip, and it never said it could pick none. The model then chose the most popular in-stock products and wrote generic reasons like "A popular choice with our customers".

**What I changed (`seam.py`, the prompt only):**
- Products must "genuinely suit the search". Popularity, rating or low price don't count.
- If nothing suits, the model answers with no lines.
- Each reason must say how the product fits the search.
- The format line (`ID | reason`) is unchanged, because the parser depends on it.

**Tests (`test.py`):** two new tests. One checks the prompt carries the "no lines at all" permission. The other checks an empty model answer gives an empty strip.

**Charter:** no change. The charter already leaves relevance and "nothing fits" to the model, and this change doesn't move any line. I did not add a code-side relevance check, because the charter says code can't know what a shopper means.

**Not done:** I made no paid calls. The fix needs a check against the real model on "kettle", a misspelling and an unstocked brand, and on some searches the strip should still work, such as "usb cable". That run costs money, so I need your approval and a spending budget for this ticket first. Tell me the budget and I'll run it, showing the running total against it.