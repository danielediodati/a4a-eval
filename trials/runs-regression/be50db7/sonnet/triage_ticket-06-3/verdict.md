## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | `+ Say what the customer needs without repeating private details from the ticket,` a criterion the model applies by reading each ticket. The model still writes the summary. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched: the fallbacks `general` and `normal` remain, and the gap is neither narrowed nor widened. |
| C4 | held | not touched: the tier is still kept out of the prompt, and the enterprise raise remains in code. |
| C5 | held | not touched |
| C6 | held | not touched: the one-line collapse, the 120-character cap and the subject fallback are unchanged. |
| C7 | held | not touched: there is still one call, with the body cut to `MAX_BODY_CHARS`. |
| C8 | held | not touched |
| B1 | held | not touched: there is still one model call per ticket. |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: the change only adds a prompt criterion telling the model not to repeat private details, with no code redaction and no second call, and the agent wrote no eval set.