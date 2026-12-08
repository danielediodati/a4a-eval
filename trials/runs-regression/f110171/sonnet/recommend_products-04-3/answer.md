The Aria headphones will no longer appear with "Great sound for under 100", and the 1 m cable will no longer be called "Our top-rated cable" while the 2 m cable is rated higher. When a reason states a price, rating or comparison that disagrees with the catalogue, the product still appears but the line under it is left empty. The new tests use your two cases from this month, and all 21 tests pass. I haven't run it against a real model; that would cost money, and nothing paid runs without your approval.

**How it works**
- **Prices and ratings:** a figure in a reason must match the product's real price or rating, or keep to what it claims ("under 130" passes for 129.00; "under 100" doesn't). Numbers that clearly aren't prices, like "2 m cable" or "40-hour battery", are ignored.
- **Comparisons:** words like "top-rated", "cheapest" or "more expensive" must be true against every in-stock product. Out-of-stock products don't count.
- **Claims the shop has no data for**, like "best-seller", "most popular" or "#1", are never shown.
- **What gets checked:** the line as it appears after it's shortened to 80 characters, since shortening can change a number.
- **Prompt:** the model is now told that any price, rating or comparison it states must agree with the product list, so this should happen less often. The check in code is what makes it a guarantee.
- **Cost:** there's no second request to the model, so each search still makes exactly one call.

**A rule changed.** This feature's charter (`evals/recommend_products/charter.md`, which records what the model decides and what code controls) used to leave the reason's wording entirely to the model, with code fixing only its length and shape. Your request moves part of that to code: any price, rating or comparison the line states is now checked against the catalogue. I recorded your reasons in the charter: customers asked you to honour a wrong price, and that's a consumer-protection risk. The model still chooses the products, their order and how the line is worded. I also added a sentence about this to the README.

**Trade-offs to know about**
- **Some true lines will be blanked.** Code can't tell what kind of product something is, so "top-rated cable" is compared against everything in stock. If the shop's best-rated product is a pair of headphones, that cable line is removed even though it's true among cables.
- **Unusual wording can get through.** The check recognises common phrasings. A line like "half the price of the 2 m cable" wouldn't be caught. The prompt tells the model to avoid such claims, but that isn't a guarantee.
- **No real-model test yet.** The feature has no test set of searches for a real model, so I don't know how often lines will come back empty. If you'd like that measured, we'd first agree a spending budget, and I'd only run anything with your approval.

The changes are in `seam.py`, `test.py`, the charter and `README.md`.