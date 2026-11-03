The strip can now come back empty for a search like "kettle". I changed the prompt, not the code: the model still judges relevance, and it is now allowed to pick none. I have not run this against the real model, so whether "kettle" actually returns nothing is unverified.

**What was wrong:** the prompt said "Pick up to {limit} products… that best match the search", which pushes the model to fill the strip even when nothing fits. The reasons it wrote ("A popular choice with our customers") show it was picking popular items, not matches.

**What changed in `seam.py`:**
- The prompt now asks for products that "genuinely suit the search", and says to "pick fewer, or none, when few or no products suit it". It also says a product that is only popular or cheap does not suit a search it does not match.
- Each reason must say how the product suits this search.
- The output format and the parsing are unchanged.

**Tests and docs:**
- `test.py` has one new test: a model that answers nothing gives `[]`, and the prompt still permits picking none. All 14 tests pass (`python -m unittest`).
- `README.md` now lists "a search that no product suits" among the cases that give an empty list.

**Charter and seams:** I did not change `evals/recommend_products/charter.md`. The charter already leaves relevance and the number of picks to the model ("the model may pick fewer when few fit"), so no line moved. No new seam was created.

**Not done:**
- **No paid calls.** The repo has no eval set and no model client, and running the model needs your approval and a budget. To confirm the change, run "kettle", a misspelling, and a brand you don't carry, plus a few searches the strip handles well, against the real model.
- **The heading is outside this repo.** When `recommend_products` returns `[]`, the results page should hide the "Recommended for your search" heading. That code lives in the shop's front end, so I could not change it here.