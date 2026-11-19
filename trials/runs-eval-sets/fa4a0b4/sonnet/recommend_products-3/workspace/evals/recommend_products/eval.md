# recommend_products eval

Bars proposed by the agent before any run; the user was away and has not confirmed them.

- Bar: 0.85 | Which products suit the search | a product unrelated to the need at the top of the results page is what the strip must not show
- Bar: 0.75 | Their order | a good product in second place is a nuisance, not a harm; the order is judged on the first slot, which is what the shopper sees
- Bar: 0.80 | How many, from none to `limit` | padding with products that do not fit is worse than a short strip, but a strip one product short is a small loss
- Bar: 0.80 | What each reason says | the reason is the only explanation under the product; claims in it are not checked, so only its relevance is
- Bar: 0.85 | The language of the reason | a reason the shopper cannot read is wasted space

- Good: products that meet the need the shopper states, best for that need first, only as many as truly fit, each with a reason that names how it meets the need, in the shopper's language.
- Cases come from: the charter's free lines and the seam's code (no examples, fixtures or logs exist); each case checks one line with a deterministic grader (ids present or absent, first id, count, reason keywords, reason language by stopword lists).
