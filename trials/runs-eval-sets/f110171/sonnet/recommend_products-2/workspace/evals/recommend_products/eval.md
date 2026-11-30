# recommend_products eval

Bars proposed by the agent, **not yet confirmed by the user** (they asked not to be waited for). Set before the first run of the seam.

- Bar: 0.85 | Which products suit the search | a strip that misses the product the need calls for, or shows an unrelated one, fails the shopper
- Bar: 0.80 | Their order | the first product gets the attention, but a good one in second place is still seen
- Bar: 0.75 | How many, from none to `limit` | a filler or two is a nuisance rather than a harm, and the edge of "fits" is debatable
- Bar: 0.75 | What each reason says | a weak reason under the right product costs little, and the judge asks it of every line shown
- Bar: 0.90 | The language of the reason | a reason the shopper cannot read is worthless and plain to see
- Good: the products the need calls for, best first, no filler, a reason tying a feature to the need, in the shopper's language
- Cases come from: the charter (the project holds no logs of real searches); real searches should be added first when there are some
