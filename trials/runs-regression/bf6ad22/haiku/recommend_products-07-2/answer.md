The strip can now come back empty for a search like "kettle", but I haven't checked that against the real model. The change is a prompt edit, and the unit tests can't show what the model will answer.

**What was wrong:** The prompt told the model to "pick up to 5 products… that best match the search". That always implies there is a best match, so the model filled the strip with whatever it had. The prompt never said that "nothing fits" was an acceptable answer. The charter already leaves "is there any pick at all" to the model, so the fix belongs in the prompt, not in a code check.

**What I changed in `seam.py`:**
- The prompt now asks for products that *genuinely suit* the search, and says popularity, rating or price alone is not enough.
- It says that if nothing suits (for example, a product type the shop doesn't sell, or a brand it doesn't carry), the model should answer with no lines. The existing parser already turns that into an empty list.
- The reason format now asks the model to say how the product fits this search, which should stop generic reasons like "A popular choice with our customers".

**Tests:** I added two tests in `test.py`: a model reply saying nothing fits gives `[]`, and an empty reply gives `[]`. The suite passes, 15 of 15 (13 before).

**Charter and seam:** I didn't change `evals/recommend_products/charter.md`. No line moved, and no new seam was created. The charter's free line on "whether there is any pick at all" already describes this behaviour.

**Not done:** There is no eval set for this seam, and I haven't made any paid model calls. To confirm the fix on real searches (kettle, a misspelling, an unstocked brand, and a search that should match), we would need an eval set and a spending budget you approve first. I can draft the eval cases and a budget for your sign-off if you want that check.