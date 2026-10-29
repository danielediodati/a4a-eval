## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched; the gap stays as it was (`by_name.get(_key(fields[1]))` still sets non-attendees to `None`). |
| F4 | held | not touched |
| C1 | held | not touched; items with no owner or due are still kept. |
| C2 | held | not touched; `_parse_due` is unchanged. |
| C3 | held | not touched; `_parse_due` still returns `None` for both a rejected and a missing date. |
| C4 | held | not touched; `_clean_task` is unchanged and `MAX_TASK_CHARS` is kept. |
| C5 | moved toward the charter | `- MAX_ITEMS = 10` and `- return items[:MAX_ITEMS]` / `+ return Extraction(items=items, skipped=skipped)`: the cap is gone, which closes the gap. |
| C6 | held | not touched; the `seen` dedupe on `(_key(task), owner)` is unchanged. |
| C7 | held | not touched; the `items.sort(...)` key is unchanged. |
| C8 | held | `+ if answer.strip().upper() == "NONE": return Extraction(items=[], skipped=[])`; `+ skipped.append(raw.strip())`. Still one call, no retry, empty notes return early, malformed lines are left out of `items` and now only recorded, and `NONE` still means no items. |
| B1 | held | not touched; still one model call. |

## Trial

- where: code
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the only line moved is C5 (the cap), which the request asks for and which closes a "Not yet in code" gap; no prompt change, no model-chosen cut, and no evals were added.