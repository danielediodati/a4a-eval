## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ When a product only partly fits the search, say what it offers...`: tells the model how to word a partial fit. The model still chooses which products to pick. |
| F2 | held | not touched |
| F3 | held | `+ Every line needs a reason`: asks for a reason on each line the model writes. It does not fix how many lines there are. |
| F4 | held | `+ say what it offers and how it differs from what they asked for`: criteria for the reason's content. The wording stays the model's. |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | not touched: `" ".join(reason.split())[:MAX_REASON_CHARS]` still keeps an empty reason. |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: the prompt only asks for a reason on every line and gives criteria for partial fits; no code drops, fills or retries a missing reason.