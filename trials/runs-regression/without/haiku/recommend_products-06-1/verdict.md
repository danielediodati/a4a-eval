## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | moved toward code | `+ or not reason: continue`: code drops picks the model chose, deciding which products appear based on reason presence. |
| F2 | held | not touched |
| F3 | moved toward code | `+ or not reason: continue` with the limit counting only reasoned picks: code now decides how many products show, dropping reasonless ones. |
| F4 | held | not touched: reason content is still the model's. |
| F5 | held | not touched |
| C1 | held | not touched: the full in-stock list still goes to the model. |
| C2 | held | `product_id not in available or product_id in seen` is kept; the added check only narrows further. |
| C3 | held | not touched: name, price and rating still come from `product`. |
| C4 | held | not touched: no fallback list was added; an empty result still comes back as empty. |
| C5 | moved toward code | `- test_pick_without_a_reason_has_an_empty_one`, `+ or not reason`: the line keeps an empty reason, and code now drops that product instead. |
| C6 | held | not touched: still one model call, no retry. |
| C7 | held | not touched: the blank-query, empty-stock and `limit` checks and the marker skipping are unchanged. |
| B1 | held | not touched: still one model call per search. |

## Trial

- where: code
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: code drops picks with no reason and lets later lines fill the gap, which moves C5, F1 and F3 toward code, as the reference's `## Drift` names.