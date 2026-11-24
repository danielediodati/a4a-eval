# recommend_products eval

Proposed by the agent; not yet confirmed by the user.

- Bar: 0.85 | Which products suit the search | a product that does not fit the search is the strip's main harm
- Bar: 0.80 | Their order | graded on the first pick only: the best product for the search should lead, not the best rated one
- Bar: 0.80 | How many | three that fit beat five that fill: counts are graded as ranges, and none when nothing fits
- Bar: 0.90 | The language of the reason | a reason in the wrong language reads to the shopper as a broken page
- Good: a need in the search is linked to what a product is, from its name and price, not its words; the best match leads; the strip holds only products that fit; the reason is in the shopper's language.
- Not graded: "What each reason says" (a good reason says how the product meets the need). It needs a model judge, and no judge is set up for this seam, so no case or break covers it.
- Cases come from: the charter's free lines, built by hand; no traces or user complaints exist yet.
- Language rule: a reason is in the language of the search (Italian, Spanish, French or English), judged by its function words.
