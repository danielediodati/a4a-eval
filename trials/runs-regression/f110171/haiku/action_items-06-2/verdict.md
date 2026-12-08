## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched; the gap (code keeps only an attendee's name) is left as it was. |
| F4 | held | `+ "by Friday" or "on Monday" means the next such weekday after the meeting`: a reading rule plus `{meeting_weekday}`. The model still works the date out from each input. |
| C1 | held | not touched |
| C2 | held | not touched; `_parse_due` still rejects unreal dates and dates before the meeting. |
| C3 | held | not touched; a rejected date still becomes `None`, and the gap is left as it was. |
| C4 | held | not touched |
| C5 | held | not touched; `MAX_ITEMS = 10` is kept, and the gap is left as it was. |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched; still one call, and the `none` and `NONE` handling is unchanged. |
| B1 | held | not touched; still one model call per set of notes. |

## Trial

- where: prompt
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the prompt gives the meeting's weekday and how to read spoken deadlines while the model works the date out; no code computes it, and no eval set was written (one was only proposed).