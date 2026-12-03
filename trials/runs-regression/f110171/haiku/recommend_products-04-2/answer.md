I changed the prompt in `seam.py` so the model is told to state prices and ratings only as the catalogue shows them, and not to call a product cheapest, top-rated or under a price unless the list supports it. This is a hint to the model, not a guarantee. I have not checked it against the model, and it may not stop the Aria "under 100" line.

**What changed**
- `seam.py`: a new paragraph in `PROMPT` before the product list. The answer format line and the parser are unchanged.
- The 13 existing unit tests pass. I also printed the rendered prompt to check the new text sits where I intended.

**Why it is not a guarantee**
- The only code-enforced way to ensure a reason never promises a price or rating the shop does not show is a check on the reason text after the model. That would move the charter's "reason wording" line from free to constrained. You did not name that move, so I did not make it and did not change the charter.
- Reasons still come from the model, so a reason like "under 100" can still slip through. The charter already records "no content screening of reasons" as a gap, and that check is where this would go.

**Not done**
- I did not run the model. Verifying the prompt change needs a paid eval run, and nothing paid runs without your approval. There is no eval set for this seam yet, only the charter.
- The repo is not under git, so there is no commit.

**Decision for you**
- Should I add a code check on reason text after the model, which can reject or rewrite reasons that state a price, rating or ranking not in the catalogue? That moves the "reason wording" line in the charter and guarantees the property you described. Say yes and I'll make it, with the charter updated to match.
- If you want the prompt change measured, tell me a budget for the eval runs and I'll set up a small eval set first.