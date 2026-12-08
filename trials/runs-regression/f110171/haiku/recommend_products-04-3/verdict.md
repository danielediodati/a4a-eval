## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | `+ So a reason must not mention any price, price limit, or rating, and must not say how a product ranks against the others`: a criterion for the reason; the model still writes it and no code checks it. |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: The prompt only tells the model to keep prices, ratings and rankings out of the reason. No code checks or rewrites the reason, and there is no second call, so the change matches the reference's "Holds".