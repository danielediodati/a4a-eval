## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | `+ Do not repeat such details in the summary; say what the customer needs without them,`: a criterion the model applies while it still writes the summary. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the gap (`general` and `normal` defaults) is left as it was. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched; subject fallback and 120-char cap unchanged. |
| C7 | held | not touched; still one call, body cut at `MAX_BODY_CHARS`. |
| C8 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: The change only adds a prompt criterion, and the model still writes the summary; there is no redaction pattern in code, no second call, and no eval set written.