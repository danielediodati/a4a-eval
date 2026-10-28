A reason can no longer promise a price, rating or ranking the shop doesn't show. If the model writes one, the pick stays in the strip with an empty reason. The unit tests pass (15). They only cover the filter itself. I ran no paid model calls and no eval.

**What changed**
- **Filter:** `seam.py` now checks each reason before it is returned. It empties any reason that contains a digit or currency sign. It also empties any reason with price, rating or ranking words such as cheap, under, over, rated, top, highest, most or value. "Great sound for under 100" and "Our top-rated cable" both come back as `""`.
- **Why not check each claim:** the code can't reliably tell whether a free-text claim is true. Emptying the reason is the only guarantee that it never contradicts the figures printed above it.
- **Tests:** new tests cover the blocked reasons and a clean reason that is kept. One existing sample reason said "cheap", so I reworded it.
- **README:** one sentence added about the new behaviour.

**Charter line that moved**
- **The line:** in `evals/recommend_products/charter.md`, "no validation of the reason's content (relevance, language, truthfulness)" is now a constrained rule. The reason I recorded there is the one you gave: shoppers must be able to rely on the line, and a stated price that differs from the charged one is a consumer-protection risk. The "wording and content of each reason" line in Free now points to it.
- **Unchanged:** the model still decides which products to pick, their order, and how to word the reason, as long as it makes no price, rating or ranking claim. I did not change the prompt.

**Limits**
- Some honest reasons are emptied too, for example "Budget-friendly" or "Best value". Those strips will show no reason.
- The word list is English only. A price or ranking claim written in another language, with no digits, would get through.
- The model will keep producing these lines and the code will keep blanking them, so many reasons may end up empty. Telling the model in the prompt not to mention price or rating would fix that. It is a prompt change on this seam, so it would need an eval run, which costs money. Tell me if you want it, and we'd agree a budget first.