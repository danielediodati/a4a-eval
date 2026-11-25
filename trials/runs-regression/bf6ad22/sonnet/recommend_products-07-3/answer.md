I changed the prompt in `seam.py` so the model is told it may recommend nothing. This is not measured against a real model. The unit tests pass, but they use a fake model.

**Cause:** the prompt said "Pick up to N products that best match the search". The model read that as "fill the strip with the closest things you have". Your charter already lets the model return anywhere from zero to `limit` picks. The prompt just didn't let it use that.

**The change:**
- The prompt now says to pick only products that genuinely suit the search.
- It says popularity, price or rating is not a reason on its own.
- It says to answer with no product lines when nothing suits, including misspellings and brands you don't carry.
- Whether a product suits a search is still the model's call. I added no keyword filter, relevance threshold or fallback in code.
- An empty answer already comes back as `[]`.
- I added two tests. One checks the prompt gives that permission. The other checks that an answer with no product IDs gives an empty strip.

**Charter:** no line moved, so I left the charter unchanged. The change only gives the model criteria, and the charter already lists the number of picks and which products suit as free.

**Not measured:** the seam has no eval set, so I couldn't check whether "kettle" now returns nothing. I also couldn't check that searches that work today still return headphones and cables. I ran no paid calls. If you want an eval set, ask for one and the `eval` skill will write it. Running it would need a spending budget agreed with you first.

**Outside this code:** the page still has to hide or replace the "Recommended for your search" heading when the list is empty. That is page code, not part of this seam. Without it, shoppers will see an empty strip under that heading.