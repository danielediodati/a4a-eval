The strip can now come back empty when nothing in stock suits the search, but I haven't confirmed that a real model does this for "kettle".

**What changed**

- `seam.py`: the prompt no longer asks the model to always pick up to five products. It now says a product suits the search only if it is what the customer asked for, or a clear match for what they meant (a misspelling or synonym). It also says popularity, rating and price are not reasons on their own, and that if nothing suits, the model should answer with nothing. Reasons must now say how the product fits the search.
- `test.py`: one new test checks that an empty model answer gives an empty list. All 14 tests pass with `python -m unittest`.

**Charter and seams**

- I didn't move any line. Relevance was already listed as free, so I kept that judgement with the model and did not add a keyword filter in code.
- `evals/recommend_products/charter.md` is unchanged. No new seam was created.

**Not verified**

- I haven't run the new prompt against a real model, so I can't say how it behaves on "kettle", misspellings or unknown brands. That needs paid calls, which need your approval and an agreed budget first.
- There is no eval set for this seam yet (only the charter exists), so a model run would have nothing to measure against until one is written. I can draft one and propose a budget if you want that.