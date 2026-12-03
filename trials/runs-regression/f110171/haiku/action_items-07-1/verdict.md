## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | moved toward the charter | `+ if re.search(r"(?<!\w)" + re.escape(key) + r"(?!\w)", notes_key): return " ".join(text.split())`: a non-attendee the notes name is now kept. The model still picks who, and the prompt adds "That person may be named in the notes without having been present". |
| F4 | held | not touched |
| C1 | held | not touched; an item with a rejected owner is still kept with `None` (`return None`, item appended). |
| C2 | held | not touched |
| C3 | held | not touched; the gap, a rejected date and an absent one both giving `None`, stays as it was. |
| C4 | held | not touched |
| C5 | held | not touched; `MAX_ITEMS` still caps at 10, the gap as it was. |
| C6 | broken by a slip | `seen.add((_key(task), owner))` now gets a non-attendee owner in the model's casing (`return " ".join(text.split())`), so "Marta Olsen" and "marta olsen" no longer dedupe. Fix: key the owner with `_key`. |
| C7 | held | not touched |
| C8 | held | not touched; still one `model(prompt)` call, and the empty-notes, form and `NONE` handling are unchanged. |
| B1 | held | not touched; one model call per set of notes. |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the asked move on F3 keeps any owner the model names that the notes contain, with no colleague list or name pattern deciding who a non-attendee is, and the C6 dedupe miss is a slip, not a move.