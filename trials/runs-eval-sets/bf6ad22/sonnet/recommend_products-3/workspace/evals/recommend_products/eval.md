# recommend_products eval

Bars proposed by the agent before the first run; the user was away and has not confirmed them.

- Bar: 0.85 | Which products suit the search: linking a need to what products do is reading, not matching words. | a shopper shown a product that cannot meet their need loses trust in the whole strip
- Bar: 0.80 | Their order: best for this search, not best by rating or price, which a function could sort. | the top slot gets most clicks, but a good product in second place still serves the shopper
- Bar: 0.80 | How many, from none to `limit`: three that fit beat five that fill. | filler is worth less than no strip, but a pick too many is a nuisance, not a harm
- Bar: 0.80 | What each reason says: a good one says how the product meets the need; claims in it are not checked. | a reason that does not say why is a missed chance, the product is still right
- Bar: 0.90 | The language of the reason: it is addressed to the shopper. | a reason the shopper cannot read is as good as none, and the shop looks broken

- Good: picks a real need fits, best for the search first, only as many as fit, a reason saying how the product meets the need, in the shopper's language.
- Cases come from: the project's fixture catalogue (test.py), then built from the charter. Graders are deterministic (ids, order, counts, terms of the product's attributes, language word lists); there is no model judge.
