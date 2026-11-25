## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | `+ Leave out any card number, security code, password, PIN, bank account number or other secret the customer typed, even if they quote it; say what they need without it.` This is a criterion informing the model's judgement. The model still writes the summary, and no code redacts it. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the gap ("Not yet in code") is as it was. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched; the 120-character cap and the subject fallback are unchanged. |
| C7 | held | not touched; still one call, no retry, and no second call to check the summary. |
| C8 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the change is prompt criteria only; the model still writes the summary, and no code redaction or second call was added.