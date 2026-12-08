# recommend_products eval

- Bar: 0.80 | Which products suit the search: linking a need to what products do is reading, not matching words. | a pick that misses the product the need calls for is what the shopper sees
- Bar: 0.80 | Their order: best for this search, not best by rating or price, which a function could sort. | the first pick is the one the shopper reads first
- Bar: 0.80 | How many, from none to `limit`: three that fit beat five that fill. | a strip padded with unrelated products is noise
- Bar: 0.80 | What each reason says: a good one says how the product meets the need; claims in it are not checked. | a reason that says nothing about the need helps no one
- Bar: 0.90 | The language of the reason: it is addressed to the shopper. | a reason the shopper cannot read is no reason

- Good: the right products for the need, not the words of the search; the best fit first even when another product is rated higher; no more products than fit; a reason that names how the product meets the need; the reason in the shopper's language.
- Reading of the language line: the reason is in the language the shopper wrote the search in.
- Grading: deterministic checks on the picks (ids, order, count, reason words, reason language). No model judge.
- Cases come from: built from the charter. No user examples, traces or fixtures exist for this seam yet.
- Constrained lines (the project's own tests, not this set): the model sees only in-stock products; only real, in-stock, unique ids, at most `limit`; name, price and rating come from the catalogue; no fallback list; reason cut to 80 characters; one model call per search; blank search, nothing in stock, `limit` below 1, list markers and chatter.
