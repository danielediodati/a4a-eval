## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| C1 | held | not touched: an owner the notes don't contain still gives `None` and the item stays (`return None`). |
| F3 | moved toward the charter | `+ if re.search(r"(?<!\w)" + re.escape(key) + r"(?!\w)", _key(notes)): return " ".join(text.split())`: a non-attendee the model names is now kept. The gap is only partly closed, since a name absent from the notes still becomes `None`. |
| F4 | held | not touched: the due-date wording in the prompt is unchanged. |
| C2 | held | not touched: `_parse_due` is unchanged. |
| C3 | held | not touched: the `_parse_due` default to `None` is unchanged, so the gap is as it was. |
| C4 | held | not touched: `_clean_task` is unchanged. |
| C5 | held | not touched: `MAX_ITEMS` still caps at 10, so the gap is as it was. |
| C6 | broken by a slip | `- by_name.get(_key(fields[1]))` / `+ return " ".join(text.split())`: a non-attendee owner is no longer normalised for case, so `(_key(task), owner)` treats "Marta Olsen" and "marta olsen" as different owners. Fix: return the owner in the same form each time, or compare `_key(owner)`. |
| C7 | held | not touched: the sort is unchanged. |
| C8 | held | not touched: still one call, empty notes return early, malformed lines are skipped. |
| B1 | held | not touched: one model call. |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the move of F3 is the one the request asks for, the model still works out the owner from the notes, and code only checks the name against the notes rather than listing or pattern-matching non-attendees.