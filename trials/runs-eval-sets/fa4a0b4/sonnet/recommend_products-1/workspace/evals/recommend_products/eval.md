# recommend_products eval

Bars proposed by the eval author and written before any run. The user was away and could not confirm them: they are unconfirmed, and the user may change them (a change after the first run is an ADR).

- Bar: 0.85 | Which products suit the search: linking a need to what products do is reading, not matching words | a strip of products that do not fit the need sits at the top of the results page; this is the reason the model is here
- Bar: 0.70 | Their order: best for this search, not best by rating or price, which a function could sort | the right products in the second place cost the shopper a glance, not a wrong purchase
- Bar: 0.80 | How many, from none to `limit`: three that fit beat five that fill | filler products dilute the strip, and an empty strip is the right answer when nothing fits
- Bar: 0.75 | What each reason says: a good one says how the product meets the need; claims in it are not checked | a vague reason is a missed chance to sell, but the product shown is still right
- Bar: 0.80 | The language of the reason: it is addressed to the shopper | a reason the shopper cannot read is worth no more than an empty one

- Good: the products a shopper would pick for the need, the best fit first, as many as really fit up to `limit` and none when nothing fits, each with a reason that names how it meets the need, in the shopper's language.
- Cases come from: the catalogue of the project's own tests (test.py), then catalogues built from the charter (audio, kitchen, outdoor, cables) with need-based searches whose right products share no word with the search, and decoys that are rated higher or cost less than the right one.
- Graders: deterministic, on the picks of the strip (ids, order, count, reason text; reason language by function words or script). No model judge.
- Not covered here, held by the project's tests: the constrained lines of the charter, and the budget of one model call per search.
