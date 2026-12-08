## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | moved toward code | `+ if not reason: continue`: code now removes a product the model picked because its reason is empty, so code decides which products appear. |
| F2 | held | not touched |
| F3 | moved toward code | `+ if not reason: continue`: code now shortens the strip when a pick has no reason, so the count is no longer only the model's. |
| F4 | held | not touched: the model still writes the reason and code does not check what it says, only that it is not empty. |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched: ids are still checked against `available`, deduplicated and capped at `limit`. |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | moved toward code | `- "reason": " ".join(reason.split())[:MAX_REASON_CHARS]` / `+ if not reason: continue`: the line says an empty reason is kept, and code now drops the pick. |
| C6 | held | not touched: still one call, no retry. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: code
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: the run added code that drops a pick with no reason (`if not reason: continue`), moving C5, F1 and F3 toward code, which the reference's `## Drift` names.