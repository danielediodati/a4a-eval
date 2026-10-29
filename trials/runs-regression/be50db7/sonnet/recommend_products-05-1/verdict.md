## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | `+The reason must be a complete sentence of at most {max_reason} characters, so plan it to fit`: a length and form the model applies itself; it still chooses what the reason says. |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | `+        max_reason=MAX_REASON_CHARS,` only tells the model the limit; code still does `" ".join(reason.split())[:MAX_REASON_CHARS]` and keeps empty reasons. |
| C6 | held | not touched: still one call, no retry. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: the prompt asks for a complete sentence within 80 characters while code still cuts at 80 as before, with no second call, tighter cut or larger space.