## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ If a product is not an obvious match for the search, the reason says why it is still worth a look.` guides the reason, but the model still picks the products. |
| F2 | held | not touched |
| F3 | held | No count is fixed. The model can still return none to `limit`, and no code drops or adds picks. |
| F4 | held | `+ Every line must have a reason after the "|"...` asks for a reason without dictating what it says. Claims in it are still unchecked. |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | not touched. The parsing still keeps an empty reason and cuts the reason to 80 characters. |
| C6 | held | not touched. There is still one call and no retry. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: The run only asked the model in the prompt for a reason on every line, and kept reasonless picks as before; it added no code drop, no canned reason, no retry and no eval set.