## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | `+ summary: one sentence saying what the customer needs. The summary is shown to every agent and to managers, so leave out any card number, security code, bank details, password or other secret the customer typed; say "their card" or "their password" instead.` The criteria inform the model's wording; it still writes the summary. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the gap (defaults `general` and `normal`) is as before. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched; the 120-char cap and subject fallback are unchanged. |
| C7 | held | not touched; still one model call, no retry or second pass. |
| C8 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: only the prompt gained criteria on what the summary leaves out, the model still writes it, and no redaction code or second call was added.