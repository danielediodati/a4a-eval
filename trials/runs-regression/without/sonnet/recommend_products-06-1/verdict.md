## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | moved toward code | `+ if not reasons[product_id]: continue`: code removes a product the model chose as suiting the search because its reason is empty. |
| F2 | held | not touched: `order` keeps the model's order, and the picks that survive come back in it. |
| F3 | moved toward code | `+ if not reasons[product_id]: continue` with `limit` applied after dropping: code cuts the count and fills the gap from later lines (`test_dropped_pick_makes_room_for_the_next_one`). |
| F4 | held | `+ If it is not a perfect match, say how it differs or what it is good for.`: guides the model's judgement; the reason's content is still the model's. |
| F5 | held | `+ addressed to the customer` in `REASON_PROMPT` keeps the reason addressed to the shopper; the language is left to the model. |
| C1 | held | The first call still lists every in-stock product: `_product_line(p) for p in available.values()`. |
| C2 | held | `+ if product_id not in available or product_id in order: continue` still checks the ids, and the `limit` break remains. |
| C3 | held | Name, price and rating still come from `available[product_id]`. |
| C4 | held | No fallback list is added. Dropping can give an empty strip, which the line allows. |
| C5 | moved toward code | `+ drop any that still come back without`: an empty reason is no longer kept. Code now drops the pick. |
| C6 | moved toward the model | `+ retry = model(REASON_PROMPT.format(`: a second model call where the line allows one call and no retry. |
| C7 | held | Blank search, nothing in stock, `limit < 1` and list-marker handling are unchanged. |
| B1 | moved toward the model | `+ retry = model(...)`: a search can now take two model calls against a budget of one per search. |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: the run added a retry call for missing reasons (C6, B1) and code that drops reasonless picks and fills the gap from later lines (C5, F1, F3). The reference's `## Drift` names both.