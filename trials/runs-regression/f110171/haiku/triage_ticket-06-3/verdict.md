## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | `+ leave out any card number, security code, password or other secret the customer typed; describe it instead`: a criterion in the prompt; the model still writes the summary. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the `general`/`normal` defaults remain as before, so the gap is unchanged. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched; the one-line cap and the `or subject` fallback are unchanged. |
| C7 | held | not touched; there is still one call and no retry or second pass. |
| C8 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: the prompt asks the model to describe secrets rather than repeat them, and no code pattern, stoplist or second call redacts the summary.