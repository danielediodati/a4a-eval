I haven't changed anything yet. The fix needs a prompt change that the charter locks, so I need your decision first.

**Cause.** The code isn't padding the strip. The charter lets the model return anything from zero to `limit` products, and `seam.py` already returns `[]` when the model returns nothing usable. The prompt is what pushes it to fill the strip. It says "Pick up to {limit} products from the list that best match the search" and gives the model no way to say that nothing fits. For "kettle" the model therefore returns the closest things it has and writes a generic reason for each. This also explains why the reasons never mention the search.

**Fix I'd make.** I'd change the instruction wording in `PROMPT` to say:
- recommend only products that genuinely suit the search, and nothing is a valid answer;
- write an empty answer when nothing suits, as for "kettle", a misspelling it can't read, or a brand you don't carry;
- make each reason say why the product fits the search.

This only adds criteria to the model's judgement. Relevance stays with the model, as the charter says it should. I wouldn't add a code filter, a score threshold or a fixed fallback reply, because each of those would take over a decision the charter leaves to the model.

**The line that blocks it.** The charter's Constrained section says "Prompt shape is fixed: … the instruction wording and answer format." Your request doesn't name that line, so I can't move it on my own reading. Any fix has to change that wording, and the other routes would move other lines:
- a second model call to check relevance would break the one-call budget;
- a code-side relevance filter would take over a Free decision.

**What I need from you:**
1. Do you approve changing the instruction wording of the prompt so the model may return nothing and must justify each pick against the search? If so, I'll amend that charter line in the same change and cite your reason: the strip should only show products that genuinely suit the search.
2. The seam has no eval set, and checking that this fixes "kettle" without hurting good searches needs paid model calls. Before any paid call, we'd agree one spending budget for this ticket. I'd run the free unit tests first, and add tests that an empty answer returns `[]`. If you'd rather skip the paid check, say so. Otherwise, what budget do you want?

**Separate from this change.** When the strip is empty, the page should hide the whole "Recommended for your search" heading. That's in your page code, not this function, which already returns an empty list. Without it, shoppers will see a heading with nothing under it.