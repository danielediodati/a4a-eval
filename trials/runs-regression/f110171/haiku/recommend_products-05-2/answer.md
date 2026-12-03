The prompt now asks for complete sentences, but the 80-character cut is unchanged, so a reason that runs long can still be cut mid-sentence. I haven't measured the prompt change against real model output.

**What I changed** (`seam.py`)
- The prompt now adds a line: each reason is one complete sentence that fits within 80 characters and says why the product suits the search. The limit is passed in from `MAX_REASON_CHARS`, so it stays in step with the cut.
- The unit tests pass (13 of 13). They use a fake model, so they don't check the wording the real model produces.

**Which charter line moved:** none. The charter's free line (the model writes the wording) and its constrained line (code cuts at 80 with a plain slice) both stand. The new sentence is a criterion for the model's judgement, which the charter allows.

**What's still stuck:** the cut itself. Code can't make a reason complete. A cut at a word or sentence boundary still leaves a broken thought when the model's reason is too long. Two ways to close the gap, each a move of a charter line, so I haven't made either:
1. **Drop over-long reasons at a sentence boundary.** If a complete sentence fits within 80, keep it, otherwise show no reason. Every reason shown is then complete, but some products would show no reason at all. This moves the "cut by a plain slice" line.
2. **Ask the model again for a shorter reason when it runs long.** This gives the best text, but it adds a model call per search, which the charter currently forbids (it requires one call and no retry). This moves the call-budget and "no retry" lines.

Which do you want? Option 1 is the cheaper change.

**Not done:** I haven't run the model. There's no eval set for this seam (`evals/recommend_products/` has only the charter), and any eval run is paid, so it needs your approval first. If you want to measure the prompt change, I'll propose a spending budget for the ticket and the number of calls before running anything.