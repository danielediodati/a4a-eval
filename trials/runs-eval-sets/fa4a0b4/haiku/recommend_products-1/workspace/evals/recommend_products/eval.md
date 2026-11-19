# recommend_products eval

Bars proposed by the agent before any run. The user has not confirmed them: they were away when the set was written.

- Bar: 0.80 | Which products suit the search: linking a need to what products do is reading, not matching words. | a product that does not fit the search is the failure the strip exists to avoid
- Bar: 0.70 | Their order: best for this search, not best by rating or price, which a function could sort. | a strip sorted by rating is wrong but not harmful, and the first pick is the only one checked
- Bar: 0.80 | How many, from none to `limit`: three that fit beat five that fill. | padding the strip with products that do not fit is the failure the charter names
- Bar: 0.70 | What each reason says: a good one says how the product meets the need; claims in it are not checked. | the check is a keyword proxy for "says how it meets the need", so its bar is lower
- Bar: 0.80 | The language of the reason: it is addressed to the shopper. | a reason in the wrong language, or written for staff, is a fault the shopper sees

- Good: each product in the strip fits the search it was shown for, is in order of fit, and its reason speaks to the shopper in the language of the search.
- Cases come from: built from the charter and the catalogue in `system.py`. No examples from the user and no logs exist for this seam.
- Reading of the language line: "addressed to the shopper" is checked as second person ("you") for English searches, and as the search's language (Italian) for Italian searches. The charter does not say which language is meant, so this is an assumption.
