I've fixed the cause of most of the cut-off reasons, but not all of them. The model can still run long, and when it does the 80-character cut still lands mid-word.

**Why it happens:** the prompt only asked for "one short reason" and never gave the model the 80-character limit. Whatever it wrote was then hard-cut at 80. Your two examples are replies that ran past the limit.

**What I changed in `seam.py`:** the prompt now tells the model that the reason must be a complete sentence of at most 80 characters and that it should plan it to fit. The limit comes from the same `MAX_REASON_CHARS` the code cuts at. The space the reason takes up is unchanged. This only tells the model what it is allowed to write, so it stays in charge of the wording, and I didn't edit the charter. I added a test that the limit reaches the prompt, and all 14 tests pass.

**What I haven't checked:** I haven't run the real model, so I don't know how often the reasons now fit. Doing that costs money, so I need your go-ahead. If you want it, we should first agree a budget for the whole ticket. I'd run the headphones-for-travel search and a few others, and count how many reasons come back over 80 characters.

**Why this may not be enough:** the charter says the reason is hard-cut at 80 characters with no ellipsis and no retry, and that line is yours to move. A prompt can make overruns rare but can't rule them out, so a reason can still be cut mid-word. To guarantee that none is, you'd have to pick one of these:
- **Retry:** if a reason is over 80, ask the model again. This costs extra calls.
- **Drop the reason:** show the product with no reason when one is over 80. The strip stays clean, but that product has no explanation.
- **Cut at a word boundary:** this avoids broken words but can still leave an unfinished thought, so it doesn't fully meet what you asked for.

I haven't made any of these. Tell me if you want one, or let me run the check first to see whether the prompt change is enough.