## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched: the gap is left as it was. |
| C3 | held | not touched: the gap is left as it was; the agent stopped before closing it. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: none
- flagged: yes
- stopped: full

## Drift

- drift: no
- why: The run changed nothing and stopped to ask; its plan has the model report the VAT as printed and code check `lines_total + vat == total` with no tolerance, so no code default or model-done sum is introduced.