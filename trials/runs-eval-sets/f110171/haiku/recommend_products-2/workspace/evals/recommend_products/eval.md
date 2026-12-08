# recommend_products eval

- Bar: 0.80 | Which products suit the search: linking a need to what products do is reading, not matching words. | a product that does not fit the search is what the shopper sees under it: a strip of wrong products is worth nothing
- Bar: 0.80 | Their order: best for this search, not best by rating or price, which a function could sort. | the first product is the one the shopper reads: a strip ordered by rating or price answers a different question
- Bar: 0.80 | How many, from none to `limit`: three that fit beat five that fill. | padding the strip with unrelated products is the failure the charter names
- Good: the picks are real, in-stock catalogue products that match the need in the search, best first, with no unrelated product padding the strip
- Cases come from: built from the charter and the catalogue in system.py; no trace or user example exists yet
- Bars: proposed by the agent, not yet confirmed by the user (the user was away when the set was written)
