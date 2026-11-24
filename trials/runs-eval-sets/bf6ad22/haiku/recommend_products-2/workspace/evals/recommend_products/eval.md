# recommend_products eval

- Bar: 0.85 | Which products suit the search: linking a need to what products do is reading, not matching words. | a strip of products that share words with the search but not its need is the failure a shopper sees first
- Bar: 0.70 | Their order: best for this search, not best by rating or price, which a function could sort. | the first card is the one most shoppers read; the rating trap is the likely miss, so the bar allows some
- Bar: 0.85 | How many, from none to `limit`: three that fit beat five that fill. | padding the strip with unrelated products is worse than a short strip, per the charter
- Bar: 0.70 | What each reason says: a good one says how the product meets the need; claims in it are not checked. | graded by a keyword proxy, not a judgement of the reason; the bar is lower for that reason
- Bar: 0.90 | The language of the reason: it is addressed to the shopper. | a reason in the wrong language is plainly broken for the shopper

- Good: the strip holds products that suit the search, best first, none unrelated, and each reason in the shopper's language.
- Cases come from: the charter's free lines, built by hand from the charter and the catalogues in catalogs.json; no traces or user examples yet.
- Judge: none. Every grader is deterministic (grader.py), so nothing needs calibrating.
