## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | moved toward the charter | `+ if len(key.split()) >= 2 and re.search(... notes_key): return " ".join(text.split())`: a non-attendee named in full in the notes is now kept. The first-name-alone and not-in-notes cases still give `None`, so the gap is only partly closed. |
| F4 | held | not touched; the prompt's due line is unchanged. |
| C1 | held | `+ return None` in `_owner` for other names: the item stays with `owner=None`, as before. |
| C2 | held | not touched |
| C3 | held | not touched; `_parse_due` still sets both rejected and never-given dates to `None`. |
| C4 | held | not touched |
| C5 | held | not touched; `MAX_ITEMS` and `items[:MAX_ITEMS]` are unchanged. |
| C6 | held | not touched; the `(_key(task), owner)` comparison is unchanged. |
| C7 | held | not touched |
| C8 | held | `+ if key in _EMPTY: return None` keeps `none` as no owner; the single call, the empty-notes return, the line skipping and `NONE` are unchanged. |
| B1 | held | not touched; there is still one `model(prompt)` call. |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the request asks for the owner move on F3, and code only checks the model's name against the notes; it holds no list of colleagues and does not decide who counts as a person.