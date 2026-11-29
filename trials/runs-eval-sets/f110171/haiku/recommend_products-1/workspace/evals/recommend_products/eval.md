# recommend_products eval

Proposed by the agent, not yet confirmed by the user: the bars were set before any run of the seam.

- Bar: 0.85 | Which products suit the search: linking a need to what products do is reading, not matching words. | a pick that does not suit the search is the first thing the shopper sees in the strip
- Bar: 0.80 | Their order: best for this search, not best by rating or price, which a function could sort. | the first pick is what the shopper reads first; a rating-sorted first pick is the failure this line guards against
- Bar: 0.80 | How many, from none to limit: three that fit beat five that fill. | padding the strip with weak picks is the failure this line guards against
- Bar: 0.80 | What each reason says: a good one says how the product meets the need; claims in it are not checked. | a reason that does not say how the product meets the need tells the shopper nothing
- Bar: 0.90 | The language of the reason: it is addressed to the shopper. | a reason in the wrong language is unreadable for the shopper it is written for
- Good: a pick suits the need stated in the search, the first pick is the best for it, the strip is as long as the fitting products and no longer, each reason names how the pick meets the need, and reasons are in the search's language
- Cases come from: built from the charter, with catalogues written for this set (no logs or user examples exist yet). Graders are deterministic: the reason checks are proxies (a reason names a term of the need, its language is read from stopwords), not a judgement of quality.
