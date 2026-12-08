# recommend_products eval

Bars were proposed by the agent and written before any run; the user was away and could not confirm them (see the report).

- Bar: 0.85 | Which products suit the search | a product unrelated to the need is worse than none, and this is the reason the model is here
- Bar: 0.75 | Their order | the top slot is the most visible, but a second-best first is a nuisance, not a harm
- Bar: 0.80 | How many, from none to limit | a padded strip is noise, but a short one still serves the shopper; an unrelated strip for an unsellable search counts double
- Bar: 0.80 | What each reason says | claims are unchecked and a vague reason does little harm, but the reason is what the shopper reads
- Bar: 0.85 | The language of the reason | a reason the shopper cannot read is wasted space
- Good: the products that fit the stated need, the best fit first even if cheaper or lower rated, no filler, each with a reason that says how it meets the need, in the shopper's language.
- Cases come from: no examples or real inputs exist in the project (README and test.py hold only a headphones and cables catalogue and fake-model tests); all cases are built from the charter on one shop catalogue in `system.py`.
