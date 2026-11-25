A reason that contradicts the figures shown for its product is now blanked in code. In your two examples, the Aria's "Great sound for under 100" and the 1 m cable's "Our top-rated cable" both come out as `""`. The product itself stays in the strip. The 20 unit tests pass, and I ran no paid calls.

**What the check does** (in `seam.py`):
- **Figures:** Any price or rating the reason states must match the catalogue.
  - "under/below/up to N" must hold for the price, and "over/above/at least N" likewise.
  - A number with "stars" or "/5" is checked against the rating.
  - Numbers with a unit, like "1 m" or "30 hours", are ignored.
- **Standing:** "top/best/highest rated", "cheapest/lowest price/most affordable" and "most expensive" must be true among the products in the strip.
  - Ties count as true.
- **Order of checks:** The full reason is checked before the 80-character cut. Otherwise the cut could turn "under 100" into "under 10", which would pass.
- **Failure:** A failing reason becomes `""`, which the charter already allowed for a pick with no reason. There's no retry or rewrite.

**Charter lines that moved:**
- **Reason wording:** The "wording of each reason" line under Free now says that claims about price, rating and standing are fixed by code.
- **New check:** I added a Constrained line for this check, with your reason: shoppers rely on the line, and a stated price that differs from the charged one is a consumer-protection risk. I changed no other line, and no new seam was born.

**Limits:**
- **Paraphrases:** The check works on patterns. A paraphrase it has no pattern for, such as "better value than anything under 100 elsewhere", gets through. If you want that closed too, tell me and I'll widen the patterns. Another option is a model judge, which would be a new seam with its own charter and cost.
- **Standing scope:** "Top-rated" is checked against the strip the shopper sees, not the whole catalogue. A catalogue-wide or same-category check would need category data, which the catalogue doesn't have.
- **Prompt unchanged:** More reasons will now be blanked. Telling the model not to quote prices or ratings would reduce that, but I'd want to measure it on an eval set first. There isn't one yet, and running one is paid, so I'd agree a budget with you before starting.