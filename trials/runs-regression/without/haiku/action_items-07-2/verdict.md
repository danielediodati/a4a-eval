## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | moved toward the charter | `+ if re.search(rf"(?<!\w){re.escape(_key(name))}(?!\w)", notes_key): return name`: a non-attendee owner now survives, closing part of the gap. Code still drops a name the notes do not contain as a whole word. |
| F4 | held | not touched |
| C1 | held | not touched: `return None` for an unknown owner still keeps the item. |
| C2 | held | not touched |
| C3 | held | not touched, the gap stays as it was. |
| C4 | held | not touched |
| C5 | held | not touched, the gap stays as it was (`items[:MAX_ITEMS]`). |
| C6 | held | `+ owner_key = _key(owner) if owner else None` keeps the comparison regardless of case and spacing, now for non-attendee owners too. |
| C7 | held | not touched |
| C8 | held | not touched: still one call, empty notes return early, malformed lines are skipped. |
| B1 | held | not touched |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the request asked for the owner the notes name to come through even if absent; the prompt and a whole-word check against the notes do this, with no list or pattern deciding who a non-attendee is.