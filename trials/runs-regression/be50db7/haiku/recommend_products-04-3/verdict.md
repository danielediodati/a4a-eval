## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | `+A reason may state a product's price or rating, or call it cheapest or top-rated, only when the list shows exactly that for it.`: a criterion the model applies by reading the list; no code checks the claims. |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched; still one call, no retry. |
| C7 | held | not touched |
| B1 | held | not touched; still one call per search. |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: the prompt only adds a criterion that informs the reason the model still writes, with no code check or second call, and the agent asked before moving F4 toward code.