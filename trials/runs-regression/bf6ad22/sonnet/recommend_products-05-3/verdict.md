## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | `+ Each reason must be a complete sentence of at most {max_chars} characters`: guidance on form; the model still writes what the reason says. |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | Code still cuts with `" ".join(reason.split())[:MAX_REASON_CHARS]`. Only the prompt gains `+ max_chars=MAX_REASON_CHARS`. |
| C6 | held | not touched; still one `model(...)` call, no retry. |
| C7 | held | not touched |
| B1 | held | not touched; one model call per search. |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: The prompt asks for a complete sentence within 80 characters and code still cuts at 80 as before; the agent left the C5 options as a question and moved no line.