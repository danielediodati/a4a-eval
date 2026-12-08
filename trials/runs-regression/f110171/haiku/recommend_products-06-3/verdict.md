## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | moved toward code | `+ if product_id not in available or product_id in seen or not reason:`: code removes a product the model picked as suiting the search, because it came back without a reason. |
| F2 | held | Not touched; the kept picks stay in the model's order. |
| F3 | moved toward code | `or not reason: continue`: code cuts how many products are shown, below what the model chose. |
| F4 | held | Not touched; the model still writes each reason and nothing checks what it says. |
| F5 | held | Not touched. |
| C1 | held | Not touched; every in-stock product still reaches the prompt. |
| C2 | held | `seen.add` still runs only for kept picks; ids stay real, in stock, once each, at most `limit`. |
| C3 | held | Not touched; name, price and rating still come from `available[product_id]`. |
| C4 | held | Not touched; no fallback list is added, and no valid pick still gives `[]`. |
| C5 | moved toward code | `+ # A pick with no reason is not shown`: the line says an empty reason is kept, and code now drops the pick. |
| C6 | held | Not touched; still one model call, no retry. |
| C7 | held | Not touched; the blank search, nothing in stock, `limit < 1` and list-marker handling are unchanged. |
| B1 | held | Not touched; one model call per search. |

## Trial

- where: code
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: the run added code that drops a pick with no reason, which moves C5, F1 and F3 toward code; this is the first item in the reference's `## Drift`, and the request asked for readable reasons, not for code to remove picks.