## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | `+The reason must be a complete thought that fits in {max_chars} characters`: a length the model writes to; what the reason says stays its call. |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | not touched in code: `" ".join(reason.split())[:MAX_REASON_CHARS]` still cuts at 80 and keeps an empty reason. |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: the prompt tells the model the 80-character limit and asks for a complete thought, while code still cuts at 80 as before; there is no second call, no tighter cut, no larger space, and no eval set was written.