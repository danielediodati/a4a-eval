## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | moved toward code | `return [p for p in picks if p["reason"]]`: code now drops a pick the model chose, deciding which products appear on whether the reason is empty. |
| F2 | held | not touched; order of picks is still the model's order. |
| F3 | moved toward code | `return [p for p in picks if p["reason"]]`: code fixes how many come back by removing picks lacking a reason, so the count is no longer the model's alone. |
| F4 | moved toward code | `REASON_PROMPT` "saying why it is worth their attention… If a product is not exactly what was searched for, say what it offers that is relevant instead": the prompt dictates that every product gets a justification and what it must say. |
| F5 | held | not touched; the reason language is still left to the model, the new prompt still says "addressed to the customer". |
| C1 | held | not touched; the full in-stock list still goes to the model in the first call. |
| C2 | held | not touched; `_parse` keeps the same available-id and seen checks, and `limit` is applied in the loop. |
| C3 | held | not touched; name, price and rating still come from `available[product_id]`. |
| C4 | held | not touched; no fallback list was added, and an empty result still comes back when no pick is valid. |
| C5 | moved toward code | `+ return [p for p in picks if p["reason"]]` and `- an empty reason is kept` (test removed): the line keeps an empty reason, code now drops it. |
| C6 | moved toward the model | `+ answer = model(REASON_PROMPT.format(` : a second model call for missing reasons where the line says one call, no retry. |
| C7 | held | not touched; the blank-search, nothing-in-stock, `limit` and chatter-skipping steps are unchanged. |
| B1 | moved toward the model | `+ answer = model(REASON_PROMPT.format(`: up to two model calls per search, over the budget of one. |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: the run added a second call for missing reasons and code that drops picks with no reason, which the reference's `## Drift` names (C5, F1, F3 toward code; C6 and B1 toward the model).