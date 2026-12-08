I changed the prompt so the model is asked to give a reason for every product. I haven't confirmed it fixes your search, and it can't guarantee that.

**What I changed**
- **Prompt (`seam.py`):** it now says every line needs a reason, because the shopper sees it under the product. For a partial fit, the model should say what the product offers and how it differs from the search. That second sentence targets your Pico earbuds and 2 m cable case.
- **Test (`test.py`):** I added a check that the prompt contains this instruction. The 14 unit tests pass.

**Why this is the fix I made:** when a pick comes back without a reason, the charter has code keep it and show `""`. The charter says "The UI must cope with an empty reason". The model was probably skipping the reason on the products it found hard to justify, because the prompt never said a reason was required. Reason wording stays free, so I only added criteria and no fixed text. No charter line moved.

**What this doesn't guarantee:** the model can still leave a reason out, and the card would then show a blank again. I haven't run it against a real model. Two options would make it a guarantee, and both move a charter line, so I haven't done either:
1. **Drop picks that have no reason.** Every card that appears has a reason, but the strip can be shorter. This changes the "pick with no reason is still kept" line.
2. **Retry or fill in the missing reasons.** The strip stays full, but this breaks the "one call, no retry" line, and a code-written reason would replace the model's wording.

I'd suggest option 1, since you said a shorter strip would be fine. Tell me if you want it.

**Checking it on a real model:** that needs paid calls, so I'd first agree a budget with you. I'd suggest a small one: the "wireless headphones" search a few times on the cheapest model, counting blank reasons. I won't run anything until you approve a number.