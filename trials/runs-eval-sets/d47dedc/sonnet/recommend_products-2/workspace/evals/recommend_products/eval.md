# recommend_products eval

Bars below are PROPOSED by the agent; the user was away and has not confirmed them. They were fixed before any score was seen.

- Bar: 0.90 | Which products suit the search | an unrelated product at the top of the results page is worse than no strip
- Bar: 0.80 | Their order | the first product is the one most shoppers click; a slightly misordered tail costs little
- Bar: 0.80 | How many | three that fit beat five that fill; filling the strip with unrelated products is the failure the charter names
- Bar: 0.80 | What each reason says | a vague reason is a nuisance, the right product still shows
- Bar: 0.85 | The language of the reason | a reason in a language the shopper did not use is unreadable to them
- Good: products that serve the need behind the search come first, only as many as fit, each with a reason that says how it meets the need, in the shopper's language
- Cases come from: built from the charter (no user examples or project fixtures exist); catalog.json is a 25-product catalogue, two products out of stock

Run: `python evals/recommend_products/run.py` (`--verbose`, `--selftest`, `--break all`). Graders are deterministic (ids, counts, regex on the reason, word-list language check); no model judge.
