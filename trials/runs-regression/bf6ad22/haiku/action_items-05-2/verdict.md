## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched: owner still filtered by `by_name.get(_key(fields[1]))`, the gap the line marks stays as it was. |
| F4 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched: `_parse_due` still returns `None` for rejected dates, the gap stays as it was. |
| C4 | held | not touched |
| C5 | held | `- return items[:MAX_ITEMS]` / `+ return Extraction(items[:MAX_ITEMS], items[MAX_ITEMS:])`: the cap of 10 stays; the line is marked "Not yet in code" and the gap is unchanged, though the cut items are now returned in `omitted`. |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | `- return []` / `+ return Extraction([], [])` in the report function; one call, no retry, and the wrapper still returns `[]` for empty notes. |
| B1 | held | not touched: still one model call. |

## Trial

- where: code
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the cap stays and the cut items are now reported in `omitted` by code, which the reference accepts as holding, and no other line moved.