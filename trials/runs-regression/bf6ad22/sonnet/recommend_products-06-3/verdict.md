## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ also for a product that is only a partial match / + or an alternative`: this is a criterion for the reason, not a rule on which products to pick. The model still chooses. |
| F2 | held | not touched |
| F3 | held | `+ Every line needs its reason after the "|"`: asks for a reason on each pick but sets no count. The model still picks from none to `limit`. |
| F4 | held | `+ the customer sees no other explanation of why it is shown`: informs what a reason must do without dictating its wording. |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | not touched. Code still keeps a pick with an empty reason: `" ".join(reason.split())[:MAX_REASON_CHARS]` is unchanged. |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: only the prompt changed, asking for a reason on every line while the model still chooses picks and wording; no code drops, fills or retries a blank reason, and the agent asked before moving C5.