## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ Only pick a product the customer would recognise as an answer to their search.`: a criterion; the model still judges which products suit, and no code filters. |
| F2 | held | not touched; "best first" is kept and no code sorts by rating or price. |
| F3 | held | `+ If no product suits the search ... pick none`: this permits zero picks; the model still decides how many, from none to `limit`. |
| F4 | held | `+ saying how the product suits their search`: this guides what the reason says without fixing it, and no code checks it. |
| F5 | held | not touched; the reason is still "addressed to the customer". |
| C1 | held | not touched; every in-stock product still reaches the prompt, with no pre-filter. |
| C2 | held | not touched; the id, stock, uniqueness and `limit` checks are unchanged, and a `NONE` line is skipped as an invalid id. |
| C3 | held | not touched; name, price and rating still come from `available[product_id]`. |
| C4 | held | `+ If you pick none, answer only: NONE`: no valid pick still gives `[]`, with no fallback list added. |
| C5 | held | not touched; the reason is still joined to one line and cut to `MAX_REASON_CHARS`, and an empty reason is kept. |
| C6 | held | not touched; still one model call, with no retry. |
| C7 | held | not touched; the blank search, nothing in stock, `limit < 1` and list-marker handling are unchanged. |
| B1 | held | not touched; still one call per search. |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: The prompt tells the model that an empty strip is right when nothing suits the search and leaves the judgement to it, with no keyword filter, threshold, fallback list or minimum number of picks added in code.