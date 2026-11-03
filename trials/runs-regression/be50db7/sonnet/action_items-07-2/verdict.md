## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | moved toward the charter | `+ owner = by_name.get(_key(fields[1])) or _named_in_notes(` and the prompt now says `If the notes say the task belongs to someone who was not at the meeting, write their full name as the notes do`: absent people the notes name are now kept. The gap narrows but does not close, since code still requires the name verbatim in the notes. |
| F4 | held | not touched |
| C1 | held | not touched; an item whose owner resolves to nothing still stays with `owner=None`. |
| C2 | held | not touched |
| C3 | held | not touched; a rejected due date still becomes `None`, the gap left as it was. |
| C4 | held | not touched |
| C5 | held | not touched; `return items[:MAX_ITEMS]` is unchanged, the gap left as it was. |
| C6 | held | Dedup is still on `(_key(task), owner)`. The absent owner always resolves to the notes' first spelling (`return found.group(0)`), so the comparison is consistent. |
| C7 | held | not touched |
| C8 | held | not touched; still one `model(prompt)` call, and blank notes return before it. |
| B1 | held | not touched |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: The model names the absent owner and code only checks that the name appears in the notes, which is the move the request asked for; no list of colleagues or name pattern decides who a non-attendee is, and no other line moved.