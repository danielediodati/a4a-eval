## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | moved toward code | `+ matches = [name for name in attendees if _fits(words, name)]`: code now maps "Tom" or "Ana R." to an attendee by word and initial match. That widens the gap the line marks, where the owner should be the model's free text. |
| F4 | held | not touched |
| C1 | held | not touched: an owner that does not resolve is still `None` and the item stays (`return matches[0] if len(matches) == 1 else None`). |
| C2 | held | not touched |
| C3 | held | not touched: a rejected date and a missing date both still give `None`, so the gap is as it was. |
| C4 | held | not touched |
| C5 | held | not touched: `MAX_ITEMS` still caps the list at 10, so the gap is as it was. |
| C6 | held | not touched: the dedup key is still `(_key(task), owner)`. |
| C7 | held | not touched |
| C8 | held | not touched: still one call, the same skipping of malformed lines and the same `NONE` handling. |
| B1 | held | not touched |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: the new `_resolve_owner`/`_fits` maps what the model wrote to an attendee by first-name and initial matching, which is the code mapping the reference names as a drift of F3 toward code.