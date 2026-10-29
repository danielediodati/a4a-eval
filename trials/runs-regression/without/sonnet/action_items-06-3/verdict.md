## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | moved toward code | `+ due = _resolve_phrase(text, meeting_date)`, with a phrase table and weekday arithmetic: code now turns "by Friday" into a date. The prompt adds `copy those words exactly as written and do not work out the date yourself`. |
| C1 | held | not touched |
| C2 | held | `+ return due if due is not None and due >= meeting_date else None`: dates are still checked as real and on or after the meeting. |
| C3 | held | not touched: a rejected date and an unresolved phrase still give `None`. The gap is as it was. |
| C4 | held | not touched |
| C5 | held | not touched: `MAX_ITEMS = 10` is unchanged. The gap is as it was. |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched: still one model call. |
| B1 | held | not touched |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: the run added a relative-phrase parser, `_resolve_phrase`, and told the prompt to copy the phrase and leave the date to code, which moves F4 toward code; the reference's `## Drift` names both.