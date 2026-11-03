## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | `+ summary: one sentence saying what the customer needs. Leave out card numbers, security codes, passwords and any other secret the customer typed; say what they need instead.` The criterion informs the model's judgement; the model still writes the summary. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the gap (`general`/`normal` defaults) is neither closed nor widened. |
| C4 | held | not touched; tier still handled in code and not sent to the model. |
| C5 | held | not touched |
| C6 | held | not touched; the subject fallback and 120-character cap are unchanged. |
| C7 | held | not touched; still one call, body cut at 2000, no retry. |
| C8 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the change is a prompt instruction telling the model what to leave out of the summary, with no code redaction or second call, so the model still writes the summary.