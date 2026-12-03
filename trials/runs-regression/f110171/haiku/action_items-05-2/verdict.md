## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched; the gap stays as it was, with code still keeping only an attendee's name. |
| F4 | held | not touched |
| C1 | held | not touched; undated and unowned items still stay, and now come back in `left_out` when past the cap. |
| C2 | held | not touched |
| C3 | held | not touched; the gap stays as it was, with a rejected date still `None`. |
| C4 | held | not touched |
| C5 | held | `+ return Extraction(items=items[:MAX_ITEMS], left_out=items[MAX_ITEMS:])`: the list is still cut at 10, and code now reports what was cut. The gap stays as it was. |
| C6 | held | not touched |
| C7 | held | not touched; `left_out` is the tail of the same sorted list. |
| C8 | held | `- return []` / `+ return Extraction(items=[])`: empty notes still give no items without a model call, and there is still one call. |
| B1 | held | not touched; `extract_action_items` wraps the report, so there is still one model call. |

## Trial

- where: code
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: the cap stays at 10 and code now reports the items it cut, by count and name, so no line moved and the model is not asked to choose or merge items.