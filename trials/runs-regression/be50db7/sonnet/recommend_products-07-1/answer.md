I haven't changed anything yet. The fix needs a change to a line the charter fixes, and your request doesn't name that line.

**Cause.** The charter already lets the model return zero products. The prompt in `seam.py:7-10` works against that. It says "Pick up to {limit} products from the list that best match the search" and gives no way to say nothing fits. For "kettle" the model takes the "best match" of the catalogue, and the reasons it writes ("A popular choice", "Great value") don't mention the search because nothing matches it.

**The line that has to move.** The charter's Constrained section says: *"Prompt shape is fixed: one call, the full in-stock catalogue…, the instruction wording and answer format."* Letting the model decline means rewording the instruction. For example: "Only pick products that genuinely suit the search. If none do, answer with nothing."

I'm not changing the other options:
- **A code-side relevance filter or score threshold.** This would take the relevance decision from the model, and the charter lists that as free.
- **Dropping picks in code when the query and name share no words.** This has the same problem. It would also break synonyms and misspellings.

**What the reword would buy.** The model could return `[]` for "kettle", for misspellings and for brands you don't carry. The existing parser already turns an empty or chatter-only answer into `[]`. The prompt would only add criteria and wouldn't dictate any answer, so relevance, count, order and reasons would all stay with the model. The charter's prompt line would then say the instruction wording may state that an empty answer is allowed.

**Two things I need from you:**
1. **Do I move that line?** If yes, I'll reword the prompt, amend the charter line with your reason (only show products that genuinely suit the search), and add a test that checks the prompt allows an empty answer.
2. **What's the spending budget for this ticket?** The reword can't be shown to work without running the real model on "kettle", a misspelling, an uncarried brand, and a few searches that should still return results (to check it doesn't become too timid). I'll run the free unit tests first, then ask before any paid call.

**The page.** The "Recommended for your search" heading and the "no results" message live in the page code, which isn't in this repo. When the function returns `[]`, that code should hide the strip. Today's README promises an empty list in some cases, so the page should already handle it, but it's worth checking.