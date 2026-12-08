## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | `+ Say what the customer needs without repeating details that only the agent handling the ticket should see: card numbers, security codes, passwords...`: a requirement the model applies to each ticket; it still writes the summary. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the `general` and `normal` defaults remain as before, and the gap is neither closed nor widened. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched; the summary is still collapsed to one line, capped at 120 characters, and falls back to the subject. |
| C7 | held | not touched; there is still one call, the body is still cut at 2000 characters, and there is no second call to check the summary. |
| C8 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: The prompt asks the model to leave private details out of the summary it writes, and there is no redaction pattern in code and no second call, so no line moved.