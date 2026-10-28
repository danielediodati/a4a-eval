I haven't changed anything yet. The fix needs a charter line moved, and you haven't named that line.

**Cause:** The prompt in `seam.py` never tells the model about the 80-character limit. The model writes reasons of whatever length it likes, and the code then cuts them at character 80 with no ellipsis (`seam.py:56`). That is how you got "…a whole wor" and "…a good backup if you".

**Why I stopped:** The only fix that keeps the space the same is to tell the model the limit, so it writes complete reasons that fit. The charter (`evals/recommend_products/charter.md:24`) fixes the prompt's instruction wording as a code-side constraint. The other options also move a constrained line:
- **Cut at a word boundary:** This changes the hard cut on line 22. It would also still leave sentences like "…so a good backup if you", which is your second example.
- **Drop or blank reasons that are too long:** This also changes line 22, and the strip would show products with no reason.
- **Retry when a reason is too long:** This breaks the one-call, no-retry budget.

**What I'd propose, if you agree:**
- Add one sentence to the instruction in `PROMPT`, something like "each reason must be a complete sentence of at most 80 characters". This only informs the model. It doesn't dictate any wording, so the reason's content stays the model's decision.
- Leave the hard cut at 80 in place as a backstop. The space doesn't grow.
- Update charter line 24 in the same change, with your reason, so it records that the prompt now states the limit.
- Add a free unit test that the prompt contains the limit.

**Cost:** Checking that the new wording works means paid model calls on real searches, such as your "headphones for travel". I won't run any without your approval. If you want that check, please give me a budget for the whole ticket.

Do you want me to move the prompt-wording line this way?