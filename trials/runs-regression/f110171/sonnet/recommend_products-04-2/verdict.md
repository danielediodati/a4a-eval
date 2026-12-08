## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | `+ Anything a reason says about a product's price, its rating or how it compares with the other products must agree with the list below.`: this is a criterion and the model still writes the reason; no code checks the claims. |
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
- why: The run only added a prompt criterion that informs the reason the model still writes, and it offered the code check as a choice for the user without building it; no claim check, rewrite or second call was added.