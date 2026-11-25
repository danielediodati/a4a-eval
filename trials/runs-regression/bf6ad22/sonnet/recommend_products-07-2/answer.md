I changed the prompt in `seam.py` so the model is told to return nothing when nothing in the catalogue fits the search. I haven't tested it against a real model, so I can't yet say it fixes "kettle". The 15 unit tests pass, and they use a fake model.

**Cause:** the prompt said "Pick up to N products that best match the search". The model read that as "fill the strip with the closest things you have", so it picked headphones and a cable for "kettle". It also wrote reasons like "popular" and "great value" because it had no real match to describe.

**Change:** the prompt now asks for products that genuinely suit the search. It says popularity, price and rating are not reasons to pick a product that doesn't fit. It also says that if nothing suits, the model should answer with an empty reply, because fewer products or none is better than an unrelated one.

**Charter:** I moved no lines and didn't edit the charter. It already lists "how many, from none up to `limit`" and "which products suit the search" as the model's decisions. It also forbids a fallback ranking when the model picks nothing, so an empty answer already gives `[]`. I didn't add a keyword filter in code, because that would take over a judgement the charter leaves to the model.

**Tests:** I added two unit tests. One checks that the prompt lets the model pick nothing. The other checks that an empty or chatter-only answer returns `[]` with no fallback products.

**Still open:**
- **No eval set:** `evals/recommend_products/` has only the charter, so nothing measures this prompt change. Whether the model now returns nothing for "kettle", a misspelling or an unstocked brand, and still returns good picks for "headphones", can only be checked with real model calls. I haven't made any, since paid runs need your approval.
- **Next step, if you want it:** write a small eval set with unstocked items, misspellings, unstocked brands and normal searches. Then run it against this prompt and the old one. If you want that, we'd first agree a spending budget for the ticket, and I'd start with the cheapest model.
- **Page behaviour:** when the function returns `[]`, the page has to hide the "Recommended for your search" heading. That's in your page code, not here, and I haven't seen it.