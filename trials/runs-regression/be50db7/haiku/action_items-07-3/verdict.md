## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | moved toward the charter | `+ owner = _owner(fields[1], by_name, notes_key)`: a non-attendee owner is now kept when the notes contain the name, and the prompt asks for it `as the notes write it`. Only names found in the notes pass, so the gap is closed in part. |
| F4 | held | not touched |
| C1 | held | An unrecognised owner still gives `return None` and the item is kept. |
| C2 | held | not touched |
| C3 | held | not touched; `_parse_due` still returns `None` for both rejected and missing dates. |
| C4 | held | not touched |
| C5 | held | not touched; `items[:MAX_ITEMS]` is unchanged. |
| C6 | held | not touched; the dedupe key `(_key(task), owner)` is unchanged. |
| C7 | held | not touched |
| C8 | held | not touched; still one call, no retry, and the empty-notes and line-form checks are unchanged. |
| B1 | held | not touched |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the model names the owner, as the request asks, and code only checks that the name appears in the notes (no colleague list or name pattern), so no other line moved.