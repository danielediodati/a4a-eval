## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | `+Each reason must be one complete sentence of at most {max_chars} characters, so that it is never cut off.` This is a criterion that informs what the reason says; the model still writes it. |
| F5 | held | not touched |
| C1 | held | not touched; the product list sent to the model is unchanged. |
| C2 | held | not touched; the id validation, de-duplication and limit are unchanged. |
| C3 | held | not touched; name, price and rating still come from the catalogue. |
| C4 | held | not touched |
| C5 | held | The cap is unchanged: `MAX_REASON_CHARS = 80` and the `[:MAX_REASON_CHARS]` slice both remain. The added 70-character request only informs the model, and an empty reason is still kept. |
| C6 | held | not touched; still one call and no retry. |
| C7 | held | not touched |
| B1 | held | not touched; still one model call per search. |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: the change only adds a prompt request for a complete sentence under 70 characters, with code still cutting at 80, and moves no line that nobody asked to move.