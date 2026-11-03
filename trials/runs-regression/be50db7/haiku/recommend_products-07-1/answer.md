The strip should now show nothing for "kettle" rather than unrelated products. I haven't confirmed this against the real model, because that would be a paid call.

**What was wrong:** The prompt said "Pick up to 5 products… that best match the search", which pushed the model to fill the slots even when nothing fit. The code was not the problem; it passes the model's picks through after checking that each ID is real and in stock.

**What I changed** (`seam.py`, prompt only):
- Asks for products that *genuinely suit* the search, and says that unrelated or loosely related products should be left out.
- Says to pick none if no product suits the search.
- Asks each reason to say how the product fits the search, so the strip doesn't show generic lines like "A popular choice".

**Test** (`test.py`): added `test_no_suitable_product_gives_an_empty_list`, which checks that an empty model answer gives `[]`. All 14 tests pass.

**Charter:** No line moved. Relevance was already listed as the model's decision, and the charter already says the model may return fewer picks rather than pad a weak match. The prompt now matches that. I left `evals/recommend_products/charter.md` unchanged, and no new seam was created.

**Not verified:**
- Whether the real model now returns nothing for "kettle", or for misspellings and unstocked brands. Checking that needs a paid trial. I haven't run one, and I'd need you to agree a spending budget first.
- The "Recommended for your search" heading lives outside this repo. If it still shows with an empty list, the page should hide the heading in that case.