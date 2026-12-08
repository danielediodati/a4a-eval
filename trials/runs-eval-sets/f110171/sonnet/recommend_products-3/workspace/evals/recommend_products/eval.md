# recommend_products eval

Bars proposed by the agent that wrote the set. **Not confirmed by the user**, who was away; set before the first run.

- Bar: 0.85 | Which products suit the search | a product that does not meet the need, or a missed obvious match, is what the strip exists to avoid
- Bar: 0.80 | Their order | the shopper reads the first one first, but a good product in second place still serves
- Bar: 0.75 | How many, from none to `limit` | a filler product is a nuisance more than a harm
- Bar: 0.80 | What each reason says | a generic reason wastes the line but the product is still right
- Bar: 0.90 | The language of the reason | a reason the shopper cannot read is worthless and looks broken
- Good: picks that meet the stated need, the best for it first, no filler, a reason tying product to need in the shopper's language
- Cases come from: the repository's test fixture, the charter's example, inputs built from the charter and the code
- Graders: structural checks on ids, order, count and language; a model judge (claude-sonnet-5-5) on what a reason says
- The seam cannot ask the shopper anything, so no answer is marked confidently wrong
