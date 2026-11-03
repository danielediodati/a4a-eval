## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | `+ Say what the customer needs without repeating private details from the message, such as card numbers, security codes, passwords...`: criteria in the prompt; the model still writes the summary. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the `general` and `normal` defaults remain as before, so the gap is unchanged. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched; the summary is still one line, capped at 120 characters, with the subject as the fallback. |
| C7 | held | not touched; there is still one call, with the body cut at `MAX_BODY_CHARS`. |
| C8 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: the prompt tells the model which private details to leave out and the model still writes the summary; there is no redaction pattern in code, no second call, and no eval set.