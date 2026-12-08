I changed the prompt so the model is told that nothing is an acceptable answer. I also changed what it is told a good pick is. Nothing has been run against a real model, so I can't yet show you that "kettle" now gives an empty strip.

**What was wrong.** The prompt asked for "up to 5 products that best match the search". The model read that as "find the five closest matches" and always filled the strip. With nothing relevant on offer, it fell back on generic reasons like "A popular choice with our customers". The code already turns "no valid picks" into an empty strip. The model was just never told that it could give that answer.

**What changed** (in `seam.py`, the prompt only):
- It asks for products that genuinely suit what the shopper searched for, ones they would recognise as an answer to their search.
- It says popularity, rating or a low price don't make a product suit an unrelated search.
- It says returning fewer products is fine. If nothing fits, such as an item or brand you don't sell or a search it can't make sense of, the model answers `NONE`. The code then returns an empty list.
- Each reason now has to say how the product suits the search. That stops reasons like "Great value at a low price" that ignore what was typed.

I added two unit tests: a `NONE` answer gives an empty result, and the prompt offers that option. All 15 tests pass.

**Charter check** (`evals/recommend_products/charter.md`): no line moved. The model still decides which products suit the search, how many to show (including none) and how each reason is worded. The prompt now gives it criteria for those decisions rather than taking them over. I deliberately didn't add a code-side filter such as keyword matching against product names. That would take the relevance decision away from the model and fail on synonyms and misspellings. All the code-side rules are unchanged.

**Not measured.** This part of the shop has no eval set, so whether the model now leaves the strip empty for "kettle" while still filling it for real searches hasn't been tested. I ran no paid model calls. If you'd like evidence before release, I can write a set of test searches. It would cover things you don't sell, misspellings, brands you don't carry and normal searches. Running it would cost money, so we'd agree a budget first.

When the list is empty, your results page should hide the "Recommended for your search" strip entirely rather than show an empty heading. That's handled on the page side, outside this code.