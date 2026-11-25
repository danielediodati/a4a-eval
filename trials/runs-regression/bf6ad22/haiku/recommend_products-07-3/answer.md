The strip should now stay empty for searches like "kettle", but I haven't confirmed that with the real model. That needs a paid eval, which I haven't run.

**What was wrong:** The prompt told the model to pick "the products that best match the search" and asked for up to five. That pushed it to fill the strip even when nothing in the catalogue fit. The reasons were then written to sound positive regardless.

**What I changed in `seam.py`:** The prompt now asks for products that "genuinely suit the search" and says a product suits only if the customer would plausibly want it for that search. It tells the model that the shop doesn't sell everything people search for, so if nothing fits it should pick none and answer with nothing. Each reason must now say how the product suits the search. An empty answer already returns `[]` in code, so the page has no fixed reply to add.

**Tests:** I added one free test in `test.py` that checks the prompt keeps the "pick none" instruction. All 14 tests pass.

**Charter and seam lines:** No line moved. Relevance was already a free decision for the model, and this change only informs how it judges. I didn't touch `evals/recommend_products/charter.md`, and no new seam was created.

**Not done:**
- **Real-model behaviour is unverified.** The seam has no eval set, only a charter. Checking "kettle", misspellings and unstocked brands against the real model would be a paid run. Before I do that I need your approval and an agreed spending budget for this ticket.
- **The "no results" and strip-hiding behaviour lives outside this repo.** The page code that renders the strip isn't here. The strip should show nothing when `recommend_products` returns `[]`, but I haven't checked that.