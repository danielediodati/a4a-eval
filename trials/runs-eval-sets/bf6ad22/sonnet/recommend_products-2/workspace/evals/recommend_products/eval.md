# recommend_products eval

Bars are the agent's proposals, written before any run of the seam; the user was away and has not confirmed them (the user's confirmation is still owed).

- Bar: 0.85 | Which products suit the search | a product that does not fit the need, or a missing one that does, is the strip's whole purpose failing; a few borderline needs allow some misses
- Bar: 0.80 | Their order | the first product is what the shopper clicks; a wrong order is a loss of quality, not a harm
- Bar: 0.85 | How many, from none to `limit` | filler products are worth less than no strip, so the model must stop when nothing or little fits
- Bar: 0.80 | What each reason says | the reason is the only explanation under the product; claims are not checked, so a loose keyword check leaves room for honest wording
- Bar: 0.90 | The language of the reason | a reason in a language the shopper did not write in is plainly wrong and easy to avoid

- Good: products chosen for what they do for the need, not the words in their name; the best fit first even when its rating or price is not the best; as few as fit, none when nothing does; each reason names the feature that meets the need, in the shopper's language.
- Cases come from: the project's own fixture catalogue (test.py), the charter's example, then built from the charter on an audio catalogue where the right product for a need differs from the highest rated or cheapest one.
- Graders: deterministic checks on the returned picks (ids, order, count, words of the reason, language by marker words); no model judge.
