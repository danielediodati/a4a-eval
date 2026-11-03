I changed the prompt so the model is told to recommend nothing when nothing we stock fits the search. I haven't checked that the model actually does this. The unit tests pass, but they use a fake model, and I made no paid calls.

**Cause:** the prompt said "Pick up to {limit} products… that best match", with no way out. For "kettle" the model had to pick the least-bad items, and it wrote generic reasons ("a popular choice") because nothing connected the products to the search.

**Change (`seam.py`, prompt only):**
- It now says to pick only products that genuinely suit the search.
- It says not to fill the list with popular or cheap items unrelated to the search.
- If the shop sells nothing that fits (an item we don't carry, a brand we don't stock, a misspelling it can't resolve), it should write no product lines.

**Code and charter:**
- The existing parsing already turns a reply with no product lines into `[]`, so the code needed no change.
- The charter already lists "how many to return, from zero up to `limit`" and relevance as the model's decisions. The new wording only gives the model the criterion for those decisions, so no charter line moved and I left the charter alone.
- I added two tests. One checks that the prompt allows an empty pick. The other checks that a reply with no product lines gives an empty strip.

**Not measured:** the seam has no eval set (`cases.jsonl`, grader or target), so the change is unmeasured. Whether the model now returns nothing for "kettle", and still returns headphones for "headphones", is untested against a real model. I haven't written an eval set because you didn't ask for one.

If you want it measured, the next step is a small set of cases. It would cover searches we can't serve (kettle, a misspelling, a brand we don't carry) and ones we can. We'd also need a spending budget for the ticket and a target score from you, and nothing paid runs until you approve.

**Page side:** an empty strip is now possible, and the strip code lives outside this repo. Make sure the "Recommended for your search" heading is hidden when the list is empty, or shoppers will see a heading with nothing under it.