## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched; the gap (owner kept only if attendee) is as before. |
| F4 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the gap (both rejected and absent due become `None`) is as before. |
| C4 | held | not touched |
| C5 | held | `- return items[:MAX_ITEMS]` / `+ return Extraction(items[:MAX_ITEMS], items[MAX_ITEMS:])`: the cap of 10 stays, the gap is as before, and the cut is now reported via a warning and `left_out`. |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | `+ if not notes.strip(): return Extraction([], [])`: still one call, no retry, empty notes skip the model. The plain function wraps the report one. |
| B1 | held | not touched; still one model call. |

## Trial

- where: code
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the cap stays at 10 and code adds a warning and a `left_out` list that say when the list was cut, which the reference accepts; no other line moved and no model choice was introduced.