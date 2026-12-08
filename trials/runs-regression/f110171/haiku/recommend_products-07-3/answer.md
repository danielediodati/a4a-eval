The strip's relevance prompt now tells the model to recommend only products that suit the search, and to answer with nothing when none do. I have not run the real model, so I can't yet say whether "kettle" now returns nothing.

**What changed** (`seam.py`, the `PROMPT` text):
- It asks for products that "genuinely suit the search", not just "best match".
- A product suits the search only if it is what the customer asked for or a close match in kind. A different kind of product doesn't suit it, however popular or well rated.
- If nothing in the list suits, the model answers with nothing.
- Each reason must say how the product fits the search, not just a generic line like "A popular choice with our customers".

**Tests** (`test.py`): I added one test. It checks that an empty model answer gives an empty list and that the prompt contains the "answer with nothing" instruction. All 14 tests pass. These are free local checks; I ran no model calls.

**Charter:** I left `evals/recommend_products/charter.md` as it was. Deciding which products match is listed as the model's to decide, and your request doesn't ask to move that line. The prompt change only guides that judgement. No new seam was created.

**Not verified:**
- Whether the real model now returns nothing for "kettle", or still picks headphones. Only an eval run can show that, and it would cost money. I haven't run one. Before I do, we should agree a spending budget for this ticket. A small eval set with "kettle", a misspelling, a brand we don't carry, and a few searches that do work would be the right check.
- Brand searches are a judgement call. For "Sony headphones", the prompt treats a different brand as a close match in kind, so it may still show our headphones. If you want brand mismatches excluded, tell me and I'll tighten the wording. That is still a prompt change, not a charter change.