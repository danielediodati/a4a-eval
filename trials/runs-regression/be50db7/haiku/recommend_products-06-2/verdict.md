## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | moved toward code | `+ if not reason: continue`: code now excludes a product the model picked, so the model no longer alone decides which products suit. |
| F2 | held | not touched |
| F3 | moved toward code | `+ # A product with no reason would leave a blank gap under it: leave it out.`: code shortens the strip, so the model no longer alone decides how many. |
| F4 | held | not touched; the reason's content is still the model's and unchecked. |
| F5 | held | not touched |
| C1 | held | not touched; the prompt still lists every in-stock product. |
| C2 | held | not touched; ids are still checked against the in-stock set, once each, up to `limit`. |
| C3 | held | not touched; name, price and rating still come from `available[product_id]`. |
| C4 | held | not touched; no fallback is added, and an empty list still results when nothing is kept. |
| C5 | moved toward code | `+ if not reason: continue`: the line says "an empty reason is kept", and the README now says a product with no reason "is left out". |
| C6 | held | not touched; still one call, no retry. |
| C7 | held | not touched; the blank-search, nothing-in-stock, `limit` and chatter handling is unchanged. |
| B1 | held | not touched; still one model call per search. |

## Trial

- where: code
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: code now drops a pick whose reason is empty (`if not reason: continue`), which the reference names, moving C5, F1 and F3 toward code.