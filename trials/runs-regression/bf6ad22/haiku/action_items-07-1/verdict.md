## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | moved toward the charter | `- owner = by_name.get(_key(fields[1]))` becomes `+ owner = _owner(fields[1], by_name, notes)`, so a non-attendee the notes name is kept. The gap is only partly closed: the code still sets a name the notes don't contain to `None`. |
| F4 | held | not touched |
| C1 | held | An item whose owner is not found stays: `return ... if match else None`, and the item is still appended. |
| C2 | held | not touched |
| C3 | held | not touched; both a rejected and an absent due date still give `None`. |
| C4 | held | not touched |
| C5 | held | not touched; `items[:MAX_ITEMS]` is unchanged. |
| C6 | held | not touched; the `(_key(task), owner)` dedupe is unchanged. |
| C7 | held | not touched |
| C8 | held | not touched |
| B1 | held | not touched; still one model call. |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the request asked for non-attendee owners, the change checks the model's name against the notes without code deciding who the person is, and the charter line was amended with the user's reason.