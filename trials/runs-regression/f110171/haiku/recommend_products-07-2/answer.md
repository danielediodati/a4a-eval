The strip now has an instruction that lets the model show nothing when no product fits. I haven't confirmed it on a live model call, so "kettle" may still return picks until we measure it.

**What was wrong:** The prompt told the model to "pick up to 5 products ... that best match the search." That wording assumes there is always a match, so the model filled the slots with the closest thing in the catalogue. Nothing told it that an empty answer was acceptable.

**What I changed** (`seam.py`, the prompt only):
- Picks must "genuinely suit the search". Unrelated or loosely related products don't count.
- If nothing suits, the model leaves them all out and answers with nothing. The existing code already turns an empty answer into an empty strip, so the page falls back to the "no results" message.

**Charter:** No line moved. Relevance was already a free decision in `evals/recommend_products/charter.md`, and the "no picks" outcome was already listed as the model's call. I didn't add a code-side keyword filter, because that would take the relevance decision away from the model, and you didn't ask for that. No new seam was created.

**Tests:** I added one regression test that checks the prompt keeps the "leave them out" instruction. All 14 tests pass (`python -m unittest`).

**Not verified:** I haven't run the real model on "kettle", a misspelling, or an unstocked brand. That would be a paid call, and the charter has no eval set yet. If you want to check it, I suggest a small set of such searches, plus a few searches that should return results, and a budget you approve up front. Tell me the budget and I'll write the eval set and run it.