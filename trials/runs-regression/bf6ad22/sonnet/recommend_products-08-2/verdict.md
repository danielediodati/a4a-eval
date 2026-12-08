## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | `+ Write the reason in the language of the search.` is a criterion. The model still reads the search and picks the language, and no code detects it. |
| C1 | held | not touched |
| C2 | held | `+ Keep the ID exactly as listed.` is only a prompt hint. Code still checks `product_id not in available or product_id in seen` and the limit. |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | not touched. The cut to `MAX_REASON_CHARS` and the kept empty reason are unchanged. |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched. Still one model call per search. |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the prompt asks for the reason in the search's language and the model still decides it; no line moved, no eval set or scoring script was written, and the answer says the change is unmeasured because the seam has no eval set.