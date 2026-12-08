# recommend_products eval

Bars proposed by the agent before any run; the user was away and has not confirmed them. They are the agent's proposal, to be confirmed or changed by the user.

- Bar: 0.85 | Which products suit the search: linking a need to what products do is reading, not matching words. | the strip's whole job: an unrelated product at the top of the results page is a visible failure
- Bar: 0.75 | Their order: best for this search, not best by rating or price, which a function could sort. | a right set in a slightly wrong order is a nuisance, not a harm
- Bar: 0.80 | How many, from none to limit: three that fit beat five that fill. | filling the strip with weak matches is worse than a short strip, but a miscount by one is mild
- Bar: 0.80 | What each reason says: a good one says how the product meets the need; claims in it are not checked. | the reason is the only explanation the shopper sees; a generic one wastes the space but harms nothing
- Bar: 0.90 | The language of the reason: it is addressed to the shopper. | a reason in a language the shopper did not use is plainly wrong, and easy for the model to avoid

- Good: products that serve the need the shopper states, even when no word of the search is in their name; the most fitting first, whatever its rating or price; only as many as fit, none when nothing does; each reason tying the product to the need, in the shopper's language.
- Cases come from: built from the charter and the seam's code (the project holds no fixtures or traces). One shared 30-product pool, a case naming the catalogue it runs on. Graders are deterministic (ids, order, counts, terms in the reason, a stopword test for the language); no model judge.
