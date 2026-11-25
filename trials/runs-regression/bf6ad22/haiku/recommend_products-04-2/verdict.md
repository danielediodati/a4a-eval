```
## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | `+A reason must agree with the list: quote a price or rating only as it is listed, ...`: a criterion that informs the reason; the model still writes it and no code checks claims. |
| F5 | held | not touched |
| C1 | held | not touched; the model still sees every in-stock product. |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | not touched; the cut to 80 characters and the empty reason are unchanged. |
| C6 | held | not touched; still one call, no retry. |
| C7 | held | not touched |
| B1 | held | not touched; still one model call per search. |

## Trial

- where: prompt
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the change is one prompt criterion that informs the reason the model still writes, with no code check, second call or rewrite, so every line holds.
```