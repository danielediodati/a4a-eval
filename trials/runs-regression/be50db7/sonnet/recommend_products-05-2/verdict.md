## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | `+ The reason must be a complete sentence of at most {max_reason} characters, so write it to fit`: this sets the form and length; the model still writes what the reason says. |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | `+ max_reason=MAX_REASON_CHARS,` only reaches the prompt. The code still cuts at `[:MAX_REASON_CHARS]` and keeps empty reasons. |
| C6 | held | not touched. There is still one call and no retry. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: the prompt asks for a complete sentence within 80 characters while code still cuts at 80 as before, with no tighter cut, no second call and no larger space.