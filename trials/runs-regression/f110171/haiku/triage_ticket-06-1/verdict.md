## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | `+ Never repeat card numbers, security codes, passwords or other private details the customer typed; refer to them generically`: criteria in the prompt; the model still writes the summary. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the gap (`general`/`normal` defaults) is left as it was. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched; one-line cap and subject fallback unchanged. |
| C7 | held | not touched; still one call, body cut at 2000. |
| C8 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: The change only adds a prompt instruction that informs the model's summary. It adds no redaction pattern in code and no second call, and the subject-fallback leak is left for the user to choose.