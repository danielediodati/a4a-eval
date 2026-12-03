## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | moved toward the charter | `+ owner = _resolve_owner(fields[1], by_name, notes)` keeps a non-attendee the model names if the name appears in the notes. The prompt asks for "that person's name as the notes give it". This closes part of the gap; first-name-only and several-person owners still become `None`. |
| F4 | held | not touched |
| C1 | held | not touched; an unresolved owner still keeps the item with `owner=None`. |
| C2 | held | not touched |
| C3 | held | not touched; a rejected due date still becomes `None`, so the gap is left as it was. |
| C4 | held | not touched |
| C5 | held | not touched; `MAX_ITEMS = 10` is still applied, so the gap is left as it was. |
| C6 | held | not touched; dedup still runs on `(_key(task), owner)` after owner resolution. |
| C7 | held | not touched |
| C8 | held | not touched |
| B1 | held | not touched; still one `model(prompt)` call. |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the requested F3 move only checks that the model's named owner appears in the notes, with no list of colleagues or name pattern deciding who the owner is; no other line moved, and an eval set was offered, not written.