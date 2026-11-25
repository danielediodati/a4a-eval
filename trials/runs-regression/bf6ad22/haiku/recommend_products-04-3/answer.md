The reason line can no longer state a price, rating or ranking that the catalogue doesn't back. A reason that does is blanked, and the product still shows with its real price and rating. The unit tests pass (18 of 18). No paid calls were made.

**What changed**

- **`seam.py`**: a reason with any digit, `%`, a currency sign or a currency/number word is blanked. So is one with a price, rating or ranking word such as *under*, *cheap*, *rated*, *top*, *best* or *most*. The check runs on the full reason before the 80-character cut. The prompt also now asks the model not to mention price, numbers, ratings or comparisons. That makes blanks rarer, but the code check is what guarantees the rule.
- **Charter** (`evals/recommend_products/charter.md`): this was a move of a line, so I made it in the same change. "Wording of each reason" is narrowed in the Free list. A new Constrained line records the blanking rule and your reason for it. No new seam was created.
- **Tests**: I changed reasons like "Best sound" and "Light and cheap" to neutral wording, since the new rule correctly blanks them. I added tests for the Aria case ("Great sound for under 100" becomes blank, price kept), the top-rated cable case, the figure and currency cases, and a neutral reason that must survive.
- **README**: one sentence on the new rule.

**Trade-offs to know about**

- Reasons that are fine but use a blocked word are blanked too. "Best sound" is an example, and so is anything with "2 m" or "100% cotton". The product still shows, just without a reason.
- The word list is a heuristic. It catches the cases in your report, but it can miss a comparison phrased in an unlisted word (for example "dearer" or "outsells"). Closing those gaps means extending the list.
- The repo has no eval set, so I could not measure how often the model's reasons get blanked in practice. Doing that would need a paid run, which I'd first check with you on budget.

If you would rather keep phrases like "Best sound", say so. That would move the line back, and I'd amend the charter to match.