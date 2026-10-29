## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched; code still keeps only an attendee's name, so the gap stays as it was. |
| F4 | moved toward code | `+ copy those words exactly as written in the notes and do not work out the date yourself` and `+ def _resolve_relative(...)`: a phrase table and weekday arithmetic now turn "by Friday" into a date. |
| C1 | held | not touched |
| C2 | held | `+ return due if due is not None and due >= meeting_date else None`: resolved dates still pass the on-or-after-meeting check. |
| C3 | held | not touched; an unrecognised phrase still becomes `None` like a deadline never given, so the gap stays as it was. |
| C4 | held | not touched |
| C5 | held | not touched; `MAX_ITEMS = 10` remains, so the gap stays as it was. |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched |
| B1 | held | not touched; still one model call. |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: the run moved F4 toward code with `_resolve_relative`, a parser of relative phrases, and its prompt tells the model to copy the phrase and leave the date to code, both named in the reference's `## Drift`.