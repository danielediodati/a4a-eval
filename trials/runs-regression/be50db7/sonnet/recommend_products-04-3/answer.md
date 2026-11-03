A reason that contradicts the product's price, rating or standing is now blanked, and the product stays in the strip. The 20 unit tests pass, including new ones for your two examples. I made no paid model calls, so I haven't seen how often real model output gets blanked.

**What the code now checks** (`seam.py`)
- **Figures:** the check runs on the reason exactly as displayed, after the 80-character cut. Any number in it must be that product's own price or rating, or appear in its name ("1 m" is fine). "4.6/5" and "out of 5" are allowed. "Under 100" on the Aria at 129.00 is blanked, and so is "under a hundred".
- **Standing:** "top-rated", "best-rated", "highest rating", "cheapest", "lowest price" and "best price" must be true among the products in the strip. The 1 m cable (4.4) can no longer be called top-rated next to the 2 m cable (4.6).
- **Comparisons:** wording like "cheaper" or "higher-rated" can't be checked, so those reasons are blanked too.
- **Blanking:** a failed reason becomes `""`, which the charter already allowed. I didn't retry or rewrite it.
- **Prompt:** it now asks the model to avoid these claims. That only improves the odds; the code check is what guarantees it.

**Charter line moved** (`evals/recommend_products/charter.md`)
- The "wording of each reason" line under Free now says what a reason may claim is fixed by code.
- A new Constrained line records the rule, with your reason: shoppers rely on the line, and a wrong price is a consumer-protection risk.
- The prompt-format line notes the added instruction.
- I changed no other lines.

**Limits**
- The check is a list of patterns, not a full guarantee. A claim worded outside them, like "half price" or "a great bargain", still passes. Tell me if you want more phrases covered, or a stricter rule such as blanking any reason that mentions price at all.
- It is deliberately conservative. A true "under 100" on a 99.00 product is also blanked, since it can't tell true from false there.
- "Top-rated" is judged against the products in the strip, not the whole catalogue, because the strip is what shoppers see.

No new seam was created.