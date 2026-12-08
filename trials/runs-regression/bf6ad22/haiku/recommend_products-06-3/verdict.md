## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | moved toward code | `+ if not reason: continue`: code now removes a product the model picked because it has no reason, so the model no longer alone decides which products appear. |
| F2 | held | not touched |
| F3 | moved toward code | `+ if not reason: continue`: code shortens the strip when reasons are missing, so the count is no longer left to the model alone. |
| F4 | held | The prompt's `+ Every line needs a reason: say why the product suits this search, or leave the product out.` asks for a reason but does not fix its wording. |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | `seen.add(product_id)` now runs after the reason check, but ids are still real, in stock, unique and capped at `limit`. |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | moved toward code | `+ if not reason: continue`: the line says an empty reason is kept, and code now drops that pick. |
| C6 | held | not touched; still one call and no retry. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: the run added code that drops a pick with no reason (`if not reason: continue`), moving C5, F1 and F3 toward code, and it let a later line supply the reason for a repeated ID.