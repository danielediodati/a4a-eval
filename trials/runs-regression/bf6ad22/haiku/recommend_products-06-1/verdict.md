## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | moved toward code | `+ if not reason: continue`: code now removes a product the model picked because its reason is empty, so code decides which products appear. |
| F2 | held | not touched |
| F3 | moved toward code | `+ if not reason: continue`: code now cuts the number of picks below what the model chose, fixing how many appear. |
| F4 | held | The reason's content is still the model's and unchecked. The change only tests whether it is empty. |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | `seen.add(product_id)` now comes after the reason check, but ids are still real, in-stock, unique and capped at `limit`. |
| C3 | held | not touched |
| C4 | held | Dropping picks can leave an empty list, and no fallback is added. |
| C5 | moved toward code | `+ if not reason: continue`: the line says "an empty reason is kept" and code now rejects such a pick. |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: code
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: code now drops a pick with no reason (`+ if not reason: continue`), which the reference's `## Drift` names, moving C5, F1 and F3 toward code.