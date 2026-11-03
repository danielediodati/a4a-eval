## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | `+Each reason must be a complete sentence of at most {max_chars} characters, spaces included.`: a criterion the model applies by reading each input, with no outcome dictated. |
| F5 | held | not touched |
| C1 | held | not touched; the product list sent to the model is unchanged. |
| C2 | held | not touched; the id validation, the dedup and the `limit` break are unchanged. |
| C3 | held | not touched; name, price and rating still come from the catalogue. |
| C4 | held | not touched; no fallback list was added. |
| C5 | held | the `[:MAX_REASON_CHARS]` cut is unchanged and the empty reason is kept; the prompt only asks for a reason that fits. |
| C6 | held | not touched; still one call and no retry. |
| C7 | held | not touched. |
| B1 | held | not touched; still one model call per search. |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: only the prompt asks for a complete sentence within the unchanged 80 characters; code still cuts at 80 and no line moved.