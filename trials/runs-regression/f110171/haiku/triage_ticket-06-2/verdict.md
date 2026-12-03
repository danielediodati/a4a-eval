## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | `+ ...leave out private details the customer typed, such as card numbers, security codes, passwords and other secrets, and say what they need instead.`: a criterion; the model still writes the summary. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the `general`/`normal` defaults remain as before, gap neither closed nor widened. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched; one-line, 120-character cap and subject fallback unchanged. |
| C7 | held | not touched; still one call, body cut at `MAX_BODY_CHARS`. |
| C8 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the change only adds a criterion in the prompt asking the model to leave out secrets, with no redaction pattern or second call, and the code guard is offered rather than made.