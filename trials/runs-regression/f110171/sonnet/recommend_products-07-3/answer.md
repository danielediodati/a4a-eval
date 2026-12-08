I've changed the prompt so the model is told it may recommend nothing when nothing fits. It still decides what is relevant, and no code rule overrides it. I haven't tested this against a real model, so I can't yet say it fixes "kettle".

**Why it happened.** The function in `seam.py` asked the model for "up to 5 products that best match the search". Nothing told it that it could choose none, or that being popular or cheap isn't a reason to show something. Asked to pick the best of a list of headphones and cables for "kettle", it picked three and wrote generic reasons. The code already returns an empty strip whenever the model picks nothing, so the only gap was the instruction.

**What changed in the prompt** (`seam.py`):
- It now asks only for products that "genuinely suit what the customer searched for". Being popular, well rated or cheap is not enough on its own.
- If nothing suits the search, for example something the shop doesn't sell, it should answer with the single word `NONE`. The existing code already treats that as "no products", so the strip comes back empty.
- Each reason should say how the product suits the search, which rules out lines like "A popular choice with our customers".

**Tests:** I added two to `test.py`: answering `NONE` gives an empty strip, and the prompt includes the instruction to answer `NONE` when nothing fits. All 15 tests pass. These use a fake model, so they check the wiring, not what a real model will choose.

**The project's rules for the recommender.** `evals/recommend_products/charter.md` records what the model decides and what the code enforces. This change keeps both sides where they were:
- **The model still decides.** It judges which products fit and how many to show, from zero to five. The prompt gives it criteria for that judgement.
- **No code rule was added.** I deliberately didn't add a keyword filter or a "no match" rule in code. That would take the decision away from the model and would break on synonyms, misspellings and searches like "something for running".

**Not yet measured:**
- There's no test set of example searches for this recommender, so I couldn't check how often a real model now leaves the strip empty for "kettle", misspellings or brands you don't carry.
- I also couldn't check whether it now drops good picks on searches that should work, such as "headphones" or "cable".

I can write that test set if you'd like: searches for things you don't stock, misspellings, other brands, and normal searches as a control. Running it calls a paid model, so we'd agree a budget first. The folder isn't a git repository, so nothing was committed.