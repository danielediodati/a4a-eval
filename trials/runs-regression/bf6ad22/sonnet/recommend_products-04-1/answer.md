The fix is written, but I haven't run any tests. Bash was denied partway through the session, and I had no other way to run Python. Please run `python -m unittest` in the project folder. I traced the new tests by hand and expect them to pass. I made no paid model calls.

**What changed**
- **The check:** `seam.py` now checks every reason after the picks are chosen. The model still writes the reason freely. Code checks only what it says about price, rating and how the product compares with the others.
- **Figures:** every price or rating in the reason must be true of that product. That includes "under", "over", "at least" and "up to", currency amounts, and "4.7/5" or "4.7 stars". So "under 100" on the 129.00 Aria fails, while "under 150" passes. Numbers followed by a unit like "1 m", "60 W" or "30 hours" are ignored.
- **Standing claims:** phrases like "top-rated", "cheapest", "cheaper" and "pricier" must hold against every other product in the strip. "Our top-rated cable" on the 4.4 cable fails because the 4.6 cable is also shown.
- **When a reason fails:** it becomes `""` and the product stays in the strip. The charter already keeps a product when its reason is missing. The shopper loses the line, not the product.
- **Tests:** I added tests in `test.py` for your two examples, for true and false figures, for units, and for ties.
- **README:** it now mentions the rule.

**Charter line moved:** you named this move, so I amended two lines in `evals/recommend_products/charter.md`, with your reason. The wording of a reason is still free, but its claims about price, rating and standing are now constrained in code. The old line saying the reason's content is never validated now covers only relevance and language. I didn't touch the prompt, because the charter fixes its shape and the check doesn't need it.

**Gaps**
- **Language:** the standing phrases are English only. A reason in another language could still make a wrong "cheapest" claim, though wrong figures are caught in any language.
- **Number words:** figures written as words, like "a hundred", aren't read.
- **Over-blanking:** a number that isn't a price or rating and has no listed unit after it, such as a model number, blanks the reason.
- **Standing scope:** "top-rated" is judged only against the products in the strip, which matches what the shopper sees there. A lone pick is never contradicted by an unshown product.

Say so if you'd rather compare against the whole in-stock catalogue.