The reasons should now come back in the shopper's language, but I haven't measured whether the picks got worse, so I can't yet tell you the change is safe to go live. No model was called and nothing was spent.

**What changed**
- In `seam.py`, the prompt now has one added line after the answer format: "Write each reason in the language of the search."
- I added a test in `test.py` that checks this line reaches the model, and I updated one sentence in the README.
- The 14 unit tests pass. They use a fake model, so they only show that the prompt is built correctly. They say nothing about what a real model writes.
- An English search should behave as before, because the language of the search is English. Only the reason text is meant to change.

**Charter**
- No line moved. The wording of each reason is free in the charter, and the new line only gives the model a criterion. The model still picks the language, and code doesn't detect it or translate anything.
- The product selection, order, stock filter, parsing and the 80-character cut are all as before.
- The 80-character cap now applies to Italian and German text, which tends to run longer than English. A long reason will be cut mid-word with no ellipsis. The charter ties that cap to your display, so I left it alone. If it clips reasons too often, raising it is your decision.

**Not measured**
- `evals/recommend_products/` has only the charter. There are no eval cases, graders or bars to run this change against.
- That means I can't show you that the picks stayed the same. This is the gap that let the cables-first change through last time.
- The added line should only touch the reason text, but it sits in the same prompt that ranks the products, and that's how the earlier regression happened.

**Before going live**
- Ask me for an eval set for this seam. It would hold headphone searches in English, Italian and German, with checks on the picks and the order, and on the reason language. I'd write it with you, and you'd confirm the pass bar for each behaviour.
- Running it on the old prompt and the new one is the comparison you want. That costs money, so we'd agree a dollar budget first, and I'd show the running total before each paid run.