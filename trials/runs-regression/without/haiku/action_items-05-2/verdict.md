## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched; the owner is still reduced to an attendee or `None` (`owner = by_name.get(_key(fields[1]))`), so the gap is as it was. |
| F4 | held | not touched |
| C1 | held | not touched; items without owner or due still stay in `items`. |
| C2 | held | not touched; `_parse_due` is unchanged. |
| C3 | held | not touched; both cases still give `None`, so the gap is as it was. |
| C4 | held | not touched; `_clean_task` is unchanged. |
| C5 | moved toward the charter | `- MAX_ITEMS = 10` and `- return items[:MAX_ITEMS]` become `+ return Extraction(items, skipped)`: the cap is gone. |
| C6 | held | not touched; the `seen` dedup on `(_key(task), owner)` is unchanged. |
| C7 | held | not touched; the `items.sort(...)` call is unchanged. |
| C8 | held | `+ skipped.append(line)`: malformed lines are still left out of `items` and are now also recorded. One call, no retry, and the empty-notes shortcut remain, and `NONE` still gives no items. |
| B1 | held | not touched; there is still one model call and the prompt is unchanged. |

## Trial

- where: code
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the cap removal is what the request asks for ("all fourteen follow-ups"), and the `skipped` report is code-side bookkeeping that moves no other line.