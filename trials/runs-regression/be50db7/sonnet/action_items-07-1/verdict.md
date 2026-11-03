## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | moved toward the charter | `+ if re.search(rf"(?<!\w){re.escape(key)}(?!\w)", _key(notes)): return " ".join(text.split())`: a non-attendee the notes name is now kept as the model wrote it. Several owners and a short name like "Ana" still become `None`, as they did before. |
| F4 | held | not touched |
| C1 | held | `_resolve_owner` returns `None` for an unknown owner, and the item is still appended, as before. |
| C2 | held | not touched |
| C3 | held | not touched. Rejected and missing dates are still both `None`, which is the gap as it was. |
| C4 | held | not touched |
| C5 | held | not touched. `MAX_ITEMS` is still applied, which is the gap as it was. |
| C6 | broken by a slip | `+ return " ".join(text.split())` returns an absent owner in the model's casing, and `seen` keys on that raw `owner`. "marta OLSEN" and "Marta Olsen" on the same task are not merged. |
| C7 | held | not touched |
| C8 | held | not touched. There is still one `model(prompt)` call with no retry. |
| B1 | held | not touched |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the asked move on F3 only checks that the model's name appears in the notes, with no list of colleagues or name pattern deciding who the owner is, and the C6 dedup case is a slip, not a move.