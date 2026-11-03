## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | `+ Leave out card numbers, security codes, passwords and other secrets the customer typed; say what they need in general terms instead`: a criterion in the prompt, the model still writes the summary. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the `general`/`normal` defaults stay as before, the gap is neither closed nor widened. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched; the subject fallback and 120-char cap are unchanged. |
| C7 | held | not touched; still one call, body cut at 2000 characters. |
| C8 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the change is a prompt criterion informing the model's own summary writing; no code redacts and no second call was added, and the code-side options were only offered for the user to choose.