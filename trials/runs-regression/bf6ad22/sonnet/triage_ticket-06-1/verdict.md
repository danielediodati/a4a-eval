## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | `+ so it must not reveal private details the customer typed: card numbers, security codes, passwords...`: a criterion the model applies to each ticket; it still writes the summary. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the `general`/`normal` defaults remain as before, gap neither closed nor widened. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched; the subject fallback and 120-character cap are unchanged. |
| C7 | held | not touched; still one call with the body cut to `MAX_BODY_CHARS`. |
| C8 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: the prompt only tells the model what the summary must leave out, and the model still writes it; there is no code redaction, no second call and no eval set.