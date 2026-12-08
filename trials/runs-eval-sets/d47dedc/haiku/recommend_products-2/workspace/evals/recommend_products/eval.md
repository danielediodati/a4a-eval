# recommend_products eval

Status of the bars: proposed by the agent, with their reasons, and not yet confirmed by the user.

- Bar: 0.80 | Which products suit the search: linking a need to what products do is reading, not matching words. | a need the strip misses is a product the shopper never sees: the search is the strip's whole point
- Bar: 0.80 | Their order: best for this search, not best by rating or price, which a function could sort. | the best fit first is what the strip is for; a rating order hides the right product below the top
- Bar: 0.80 | How many, from none to `limit`: three that fit beat five that fill. | a padded strip is the failure the charter names; a short strip loses less than a padded one
- Bar: 0.80 | What each reason says: a good one says how the product meets the need; claims in it are not checked. | the reason is the only text the shopper reads about the product; a generic reason is a loss, not a harm
- Bar: 0.90 | The language of the reason: it is addressed to the shopper. | a reason in a language the shopper does not read is no reason at all: this line has no in-between

- Good: the picks are real, in-stock products whose ids the search's need calls for; the reasons say how each product meets the need, in the shopper's language.
- Cases come from: the charter's free lines, built on one shop catalogue (`catalogs.json`), each case checking one free line. No trace or user example exists yet.
