## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched; the gap (only an attendee's name kept, anyone else `None`) is left as it was. |
| F4 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the gap (a rejected date and an absent one both `None`) is left as it was. |
| C4 | held | not touched |
| C5 | held | `+ return ExtractionReport(items[:MAX_ITEMS], items[MAX_ITEMS:])`: the cap of 10 stays, so the gap is left as it was. Code now reports the cut items and warns with `+ f"{len(report.omitted)} action item(s) over the limit..."`. |
| C6 | held | not touched |
| C7 | held | not touched; the sort still runs before the split into `items` and `omitted`. |
| C8 | held | not touched; still one model call, and `+ return ExtractionReport([], [])` for empty notes. |
| B1 | held | not touched; still one call per set of notes. |

## Trial

- where: code
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: the cap stays and code adds a warning with a count and an `omitted` list, which is one of the reference's holds; the model is not asked to choose or merge items.