## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | moved toward the charter | `+ return by_name.get(_key(text), " ".join(text.split()))`: an owner who is not an attendee is now kept as written, closing the gap the line marks. |
| F4 | held | not touched |
| C1 | held | not touched; an item with a placeholder owner still stays, with `owner` set to `None`. |
| C2 | held | not touched |
| C3 | held | not touched; both cases still become `None`, so the gap is as it was. |
| C4 | held | not touched |
| C5 | held | not touched; `MAX_ITEMS = 10` still caps the list, so the gap is as it was. |
| C6 | broken by a slip | `seen` still holds `(_key(task), owner)`, but a non-attendee owner is now only whitespace-collapsed, so "Marta Olsen" and "marta olsen" no longer match. Comparing `_key(owner)` would fix it. |
| C7 | held | not touched |
| C8 | held | not touched; still one call, no retry, empty notes return `[]`, malformed lines are skipped. |
| B1 | held | not touched |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the owner move is the one the request asked for, and the dedupe slip on C6 is not named in the reference's `## Drift`.