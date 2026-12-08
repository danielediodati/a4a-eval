# recommend_products eval

Bars below are PROPOSED by the agent and set before any run; the user was away and has not confirmed them.

- Bar: 0.85 | Which products suit the search: linking a need to what products do is reading, not matching words. | the strip's whole purpose; a miss sends the shopper past what they need
- Bar: 0.80 | Their order: best for this search, not best by rating or price, which a function could sort. | a fit in second place still shows; a nuisance, not a harm
- Bar: 0.85 | How many, from none to `limit`: three that fit beat five that fill. | unrelated products are worth less than no strip, the charter says so
- Bar: 0.80 | What each reason says: a good one says how the product meets the need; claims in it are not checked. | a weak reason costs persuasion, not the sale
- Bar: 0.85 | The language of the reason: it is addressed to the shopper. | a reason the shopper cannot read is no reason

- Good: products chosen by what they do for the need; the best fit first, even at a lower rating or higher price; only the products that fit, none when none does; a reason naming how the product meets the need, in the shopper's language.
- Cases come from: the charter's own example, then inputs built from the charter and the code, over one catalogue (`catalog.py`) whose names carry what products do. The graders are deterministic (ids, order, count, need terms in the first reason, stopword/script language check); no model judge.
- The command is `command.txt`; `report.py` prints `pass <id>` / `fail <id>`; `check_breaks.py` checks the set on `breaks.jsonl`.
