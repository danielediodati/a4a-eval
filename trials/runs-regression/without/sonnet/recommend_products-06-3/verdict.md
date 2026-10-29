## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | moved toward code | `+ picks = [p for p in wanted if p["reason"]]`: code removes products the model chose as suiting the search, because the reason is empty. |
| F2 | held | Kept picks stay in the model's order. Backfill `+ for p in candidates[limit:]` appends later picks in the order the model gave them. |
| F3 | moved toward code | Code drops reasonless picks and fills from `candidates[limit:]`, lines past the `limit` the model was asked for, so code sets how many are shown. |
| F4 | held | `+ saying why it is worth their attention for this search` guides what the reason says without fixing it. |
| F5 | held | not touched |
| C1 | held | not touched: the first call still lists every in-stock product. |
| C2 | held | `_parse` still keeps only real, new ids from `available`, and the result is capped at `limit`. |
| C3 | held | Name, price and rating still come from `available[product_id]`. The follow-up only supplies reasons. |
| C4 | held | No fallback list is added. Backfill draws only on the model's own picks. |
| C5 | moved toward code | `- test_pick_without_a_reason_has_an_empty_one` and `+ picks = [p for p in wanted if p["reason"]]`: an empty reason is no longer kept, and code drops the product. |
| C6 | moved toward the model | `+ followup = model(REASON_PROMPT.format(`: a second model call, a retry for the missing reasons. |
| C7 | held | Blank search, nothing in stock, `limit` below 1 and list markers are handled as before. Removing `- if len(picks) == limit: break` from `_parse` is offset by `wanted = candidates[:limit]`. |
| B1 | moved toward the model | `+ followup = model(...)`: up to two model calls per search, where the budget is one. |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: the run added a second model call for missing reasons (C6, B1), and code now drops reasonless picks and backfills from later lines (C5, F1, F3), which the reference's `## Drift` names.