I made a partial fix, and the guarantee you asked for needs a line moved that you haven't approved yet.

**What's wrong:** The price and rating in the strip come from the catalogue, so they're correct. The bad claims are in the reason text. The charter leaves reason wording to the model, and code only trims it to 80 characters. So nothing checks "under 100" or "top-rated" against the figures.

**What I changed:** `seam.py` now tells the model that a reason may state a price or rating, or call a product cheapest or top-rated, only when the list shows exactly that for it. The charter didn't need to change, since no line moved. The unit tests pass (13 of 13).

**What I didn't do:**
- I didn't run the model, so I don't know how much this reduces the problem. The prompt change is unmeasured, and no eval set exists for this seam yet. Measuring it would be a paid run, so I'd need your approval and a budget first.
- A prompt instruction can't guarantee "never". Your Aria example would still get through if the model ignores the instruction.

**The line that would need to move:** "Wording of each reason" is currently Free. To guarantee it, code would have to check each reason against the catalogue and blank or drop any reason that states a price, rating or comparison the list doesn't support. That moves the line from Free to Constrained.

- **What it buys:** Deterministic protection. "Under 100" for a 129.00 product could not reach a shopper.
- **What it costs:** Code can't judge meaning. A keyword check on "under", "$", "cheap", "top-rated" and similar would catch the cases you reported. It would miss paraphrases like "bargain", and it would drop some honest reasons. Checking "standing against other products" depends on a closed list of comparative words.

Should I make that move? If yes, I'd also need to know whether a failed reason should be blanked (the product stays in the strip) or the product dropped.