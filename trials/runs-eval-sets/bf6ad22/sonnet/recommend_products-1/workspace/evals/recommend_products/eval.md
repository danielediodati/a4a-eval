# recommend_products eval

- Bar: 0.85 | Which products suit the search: linking a need to what products do is reading, not matching words. | a product that does not do what the shopper needs, or a missed one that does, makes the strip worthless at the top of the results page
- Bar: 0.70 | Their order: best for this search, not best by rating or price, which a function could sort. | the first slot is the most seen, but a second-best first is a smaller miss than a wrong product
- Bar: 0.80 | How many, from none to `limit`: three that fit beat five that fill. | filling the strip with products that do not fit is worse than a short strip, and anything for a search nothing answers is worst
- Bar: 0.75 | What each reason says: a good one says how the product meets the need; claims in it are not checked. | a vague reason is a weaker strip, not a wrong one; the check on wording is coarse
- Bar: 0.90 | The language of the reason: it is addressed to the shopper. | a reason in a language the shopper did not write is plainly wrong and the check is unambiguous

- Good: the products the shopper's need calls for, the best fit first whatever its rating or price, no filler, and a reason in the shopper's own language that says how the product meets the need.
- Cases come from: the project's own fixture (test.py CATALOG), then inputs built from the charter on catalogues of audio, kitchen, bags, cables and Italian-named goods, with needs worded as a shopper does and products whose names carry what they do. Checks are deterministic (ids picked, first pick, count, a reason's words and language); no model judge. Bars were proposed by the agent while the user was away and are not yet confirmed.
