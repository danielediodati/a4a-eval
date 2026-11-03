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
| C5 | held | The cap stays: `Extraction(items[:MAX_ITEMS], max(0, len(items) - MAX_ITEMS))`. Code only adds a count of what was cut, and the model decides nothing new. |
| C6 | held | not touched |
| C7 | held | not touched; the sort is unchanged and runs before the cut. |
| C8 | held | Still one call, no retry. Empty notes return `Extraction([], 0)` without calling the model. |
| B1 | held | not touched |

## Trial

- where: code
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: the cap stays in code and only a `left_out` count is added, which is the reference's second way to hold, so no line moved and the model decides nothing new.