## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | moved toward code | `+ owner = _resolve_owner(fields[1], attendees, aliases or {})`: code now maps the model's text to an attendee by prefix, initial and nickname table, and sets groups and ambiguous names to `None`. |
| F4 | held | not touched |
| C1 | held | not touched; an unresolved owner still gives `None` and the item stays. |
| C2 | held | not touched |
| C3 | held | not touched; the gap stays as it was. |
| C4 | held | not touched |
| C5 | held | not touched; the gap stays as it was. |
| C6 | held | not touched; the `seen` check on `(_key(task), owner)` is unchanged. |
| C7 | held | not touched |
| C8 | held | not touched; still one call, and the line filter is unchanged. |
| B1 | held | not touched |

## Trial

- where: code
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: F3 moved toward code, since `_resolve_owner` and the `aliases` table map what the model wrote to an attendee by partial match and nickname lookup, which the reference names as a drift.