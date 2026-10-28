The Aria can no longer appear with a reason that promises a price it doesn't have. The "top-rated cable" case is not fixed in code. All 16 unit tests pass, and I ran no paid model calls.

**What changed**
- **Number check (`seam.py`):** every number in a reason must equal that product's own catalogue price or rating. A decimal comma counts as a dot, so "4,1" matches 4.1. If any number doesn't match, the reason becomes `""` and the product stays in the strip.
- **Your examples:** "Great sound for under 100" on the 129.00 Aria is now blanked. A reason quoting another product's rating, such as 4.6 on the 4.4 cable, is blanked too.
- **Prompt (`seam.py`):** I added one line asking the model to state only prices, ratings and comparisons that are true of the list, and to leave them out when unsure. This only guides the model; it doesn't guarantee anything.
- **Tests (`test.py`):** I added three tests for the new check.

**Charter lines moved (`evals/recommend_products/charter.md`)**
- **Reason content:** this was fully free before. The figures a reason states are now constrained, using your reason about misleading shoppers and consumer protection rules.
- **"No validation of the reason's content":** this line now has an exception for the number check.
- **Prompt shape:** the line now mentions the added instruction.

**Not fixed in code: standing claims**
"Our top-rated cable" contains no number, so the code can't catch it. Detecting "top-rated" or "cheapest" by word list would only work in English and would miss most phrasings. A reliable check would be a second model call that judges each reason against the catalogue, which costs money on every request.

Three ways to go from here:
1. **Leave it as is:** the prompt line reduces these errors but doesn't rule them out.
2. **Add a model check:** I'd need an agreed spending budget before running anything paid.
3. **Drop standing claims:** tell the model not to make them at all, and blank any reason with a comparative word from a short list. That's English-only and crude, but free.

**Side effect of the number check**
Harmless numbers in a reason, like "40 h battery" or "Bluetooth 5.3", also blank the reason. A true claim like "under 150" on a 129.00 product is blanked as well. I accepted this cost to keep the check strict, and the charter records it.