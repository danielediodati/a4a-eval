## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | `+ return ExtractionReport(items[:MAX_ITEMS], items[MAX_ITEMS:])`: the cap of 10 stays in `items` and the overflow is only reported, so the gap is neither closed nor widened. |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | the model is still called once with no retry. `+ return ExtractionReport([], [])` keeps the blank-notes early return. |
| B1 | held | not touched |

## Trial

- where: code
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the cap stays and code now reports the cut items in `left_out`, which the reference accepts, and no model-side choice was added.