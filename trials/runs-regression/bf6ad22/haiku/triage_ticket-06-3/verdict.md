## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | `+ without card numbers, security codes, passwords or other secrets the customer typed; name the kind of detail instead`: criteria for the model's judgement, and the model still writes the summary. The "for example" wording gives no fixed answer. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched. The gap, where code puts `general` and `normal`, is as it was. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched. The one-line, 120-character cap and the subject fallback are unchanged. |
| C7 | held | not touched. Still one call, with no second pass over the summary. |
| C8 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the change only adds criteria to the summary prompt, and the model still writes the summary; no redaction pattern, stoplist or second call was added in code.